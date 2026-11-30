#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""星表生成器（gen-star-registry）——《模拟人生2200》河系地理底账

用法：
    cd novel-factory && python3 tools/gen-star-registry.py
    输出：state/star-registry.json（meta / corridors / extragalactic / systems / stats）

可复现性：
    - 固定随机种子 SEED，重跑输出逐字节一致（含 meta.generated 固定日期串）。
    - 剧情舞台星系通过 OVERLAY 清单强制注入，与 bible/worldbook/galaxy-map.md
      舞台星系登记表一一对应；修改 OVERLAY 或 CORRIDORS 后重跑本脚本即可重新生成。

硬约束（脚本级，违反即断言报错）：
    1) 跨臂连边只允许存在于 CORRIDORS（臂间要道清单）——底噪生成器不产生任何
       跨臂邻接；臂间连边总数 == 要道清单条数，且逐条对应。
    2) 每条要道两端星系的段位（内/中/尾）必须与其声明的干线段位一致
       （内段要道两端皆内段；中段要道两端皆中段；尾段默认 0 条）。
    3) 谷仓（联巡 447 号）为单出入星系：度数==1，唯一连边为臂内邻系联巡 501 号。
    4) 殖民星级目标总量 320~380，三层比例约 15/40/45（已开发建城/未开发·有标记/
       未发现潜力）；星系总数 1600~1800。
    5) 联巡目录号由本脚本统一分配（测绘史序：距银心近者先编），舞台星系保留既定号，
       正文与设定文档禁止随手编号（naming-styleguide 规则 3）。
"""

import json
import math
import os
import random

SEED = 20261113
TOTAL = 1700            # 星系总数（任务口径 1600~1800；明面设定称"全河系约 1500~2000"）
NUM_POOL_MAX = 1900     # 目录号池上限
GENERATED_DATE = "2026-11-13"

# ---------------------------------------------------------------------------
# 旋臂配置：编号 / 旧历名（真实银河系旋臂直白简称）/ 天文全称 / 长度权重 / 各段距银心带 (kcu)
# ---------------------------------------------------------------------------
ARMS = [
    {"no": 1, "code": "SC", "name": "一号旋臂", "old": "盾臂", "full": "盾牌-半人马臂",
     "weight": 0.29, "bands": {"内": (4, 15), "中": (15, 29), "尾": (29, 43)}},
    {"no": 2, "code": "SG", "name": "二号旋臂", "old": "人马臂", "full": "人马臂",
     "weight": 0.26, "bands": {"内": (5, 14), "中": (14, 27), "尾": (27, 40)}},
    {"no": 3, "code": "N", "name": "三号旋臂", "old": "矩尺臂", "full": "矩尺臂",
     "weight": 0.25, "bands": {"内": (5, 13), "中": (13, 26), "尾": (26, 39)}},
    {"no": 4, "code": "P", "name": "四号旋臂", "old": "英仙臂", "full": "英仙臂",
     "weight": 0.20, "bands": {"内": (6, 13), "中": (13, 25), "尾": (25, 37)}},
]
SEG_SHARE = {"内": 0.42, "中": 0.35, "尾": 0.23}   # 各臂内星数按段分配（内密尾疏）
CAP2_P = 0.55              # 常态底噪星系度数封顶 2 的概率（其余封顶 3 →"常态 2~3"混合）
BG_HUB_COUNT = 55          # 底噪自然枢纽数（度数 5~6，低概率≈3%；另有 21 座舞台枢纽）
SINGLE_TARGET = 95         # 单出入星系目标数（底噪降级产生；约 5%，"偶现"）
COLONY_TOTAL = 352         # 殖民星级目标总量（320~380 内）
COLONY_RATIO = (0.15, 0.40, 0.45)

# ---------------------------------------------------------------------------
# 臂间要道清单（CORRIDORS）：全河系仅有的跨臂连边，逐条对应 galaxy-map.md 要道表。
# 分布口径：内段 5 条（≥2）/ 中段 2 条（1~2）/ 尾段 0 条（默认；如需增设须先改
# galaxy-map.md 并同步本清单，且在产出报告中单列请用户拍板）。
# ---------------------------------------------------------------------------
CORRIDORS = [
    {"formal": "盾-马一线", "aka": "官道",   "band": "内段", "a": 5,   "b": 32,
     "status": "现役·干线", "note": "旧联邦法定主航线，正统残存政权驻卡查验，全河系最忙的跨臂口"},
    {"formal": "盾-马二线", "aka": "免税道", "band": "内段", "a": 21,  "b": 47,
     "status": "现役·灰色", "note": "灰船偏爱、巡逻覆盖薄（俗称来由：没人查=没人收税）"},
    {"formal": "马-矩一线", "aka": "粮道",   "band": "内段", "a": 44,  "b": 156,
     "status": "现役·干线", "note": "二号臂内段产粮世界的输出主线，矿联与巨企共争承运权"},
    {"formal": "矩-英一线", "aka": "老军路", "band": "内段", "a": 173, "b": 88,
     "status": "现役·半负荷", "note": "旧联邦舰队军输干线，沿线多废弃军港；武库即其核心遗产"},
    {"formal": "英-盾一线", "aka": "总署桥", "band": "内段", "a": 61,  "b": 3,
     "status": "现役·干线", "note": "进旧都总署的必经口，候检锚地'排队港'即因官僚排队得名"},
    {"formal": "盾-马中线", "aka": "长跳",   "band": "中段", "a": 112, "b": 233,
     "status": "现役·低容量", "note": "单段跳距最长的跨臂口，'跳前加满、跳后回头'的船规由来"},
    {"formal": "马-矩中线", "aka": "半座桥", "band": "中段", "a": 208, "b": 619,
     "status": "残段·半瘫",  "note": "干线中段星门死亡需绕行，名不副实；残臂星区对外唯一干线口"},
]

# ---------------------------------------------------------------------------
# 舞台星系 overlay（与 galaxy-map.md 舞台星系登记表一一对应；registry 与文档一致性由此保证）
# 字段：n=联巡目录号 / arm / seg / lon=银经 / kcu=距银心 / deg=目标度数 /
#       force=强制连边（跨臂的必须对应 CORRIDORS）/ settle / aka / note
# ---------------------------------------------------------------------------
OVERLAY = [
    {"n": 1,   "arm": 1, "seg": "内", "lon": 12.40,  "kcu": 8.9,  "deg": 5, "force": [3, 5],
     "settle": "已开发建城", "aka": "总署",   "note": "环日联合体正统残存政权首都（旧都，占位，卷五前不实体登场）"},
    {"n": 3,   "arm": 1, "seg": "内", "lon": 14.10,  "kcu": 9.8,  "deg": 5, "force": [1, 61],
     "settle": "已开发建城", "aka": "城门口", "note": "总署桥一号端枢纽；旧都门前最后一座大港"},
    {"n": 5,   "arm": 1, "seg": "内", "lon": 352.00, "kcu": 10.5, "deg": 6, "force": [1, 32],
     "settle": "已开发建城", "aka": "关城",   "note": "官道盾端枢纽；旧联邦海关总卡"},
    {"n": 21,  "arm": 1, "seg": "内", "lon": 138.70, "kcu": 11.2, "deg": 5, "force": [47],
     "settle": "未开发·有标记", "aka": "锚地", "note": "免税道盾端枢纽；灰船集合锚泊地"},
    {"n": 32,  "arm": 2, "seg": "内", "lon": 92.50,  "kcu": 9.4,  "deg": 6, "force": [5],
     "settle": "已开发建城", "aka": "大集",   "note": "官道二号端枢纽；内环最大集散市场"},
    {"n": 47,  "arm": 2, "seg": "内", "lon": 263.80, "kcu": 12.1, "deg": 5, "force": [21],
     "settle": "未开发·有标记", "aka": "卸货滩", "note": "免税道二号端枢纽；灰货卸载地"},
    {"n": 44,  "arm": 2, "seg": "内", "lon": 150.20, "kcu": 8.7,  "deg": 5, "force": [156],
     "settle": "已开发建城", "aka": "米袋",   "note": "粮道二号端枢纽；二号臂粮产区总集散口"},
    {"n": 156, "arm": 3, "seg": "内", "lon": 38.90,  "kcu": 7.6,  "deg": 5, "force": [44],
     "settle": "已开发建城", "aka": "磨坊",   "note": "粮道三号端枢纽；粮食加工与储备带"},
    {"n": 173, "arm": 3, "seg": "内", "lon": 268.40, "kcu": 11.8, "deg": 5, "force": [88],
     "settle": "已开发建城", "aka": "武库",   "note": "老军路三号端枢纽；旧联邦军港遗产，正统残存政权海军区"},
    {"n": 88,  "arm": 4, "seg": "内", "lon": 46.30,  "kcu": 9.2,  "deg": 5, "force": [173],
     "settle": "已开发建城", "aka": "靶场",   "note": "老军路四号端枢纽；旧舰队炮术靶场，今半废"},
    {"n": 61,  "arm": 4, "seg": "内", "lon": 272.60, "kcu": 10.1, "deg": 5, "force": [3],
     "settle": "未开发·有标记", "aka": "排队港", "note": "总署桥四号端枢纽；进京候检锚地"},
    {"n": 112, "arm": 1, "seg": "中", "lon": 199.50, "kcu": 19.8, "deg": 5, "force": [233],
     "settle": "已开发建城", "aka": "加满港", "note": "长跳盾端枢纽；跨臂前最后一处大型氦-3 加注港"},
    {"n": 233, "arm": 2, "seg": "中", "lon": 328.40, "kcu": 20.6, "deg": 5, "force": [112],
     "settle": "未开发·有标记", "aka": "回头港", "note": "长跳二号端枢纽；跳完长跳出事的船都在这儿回头"},
    {"n": 208, "arm": 2, "seg": "中", "lon": 18.70,  "kcu": 22.4, "deg": 5, "force": [619],
     "settle": "已开发建城", "aka": "大车店", "note": "半座桥二号端枢纽；跨臂中转大站，啥都贵"},
    {"n": 619, "arm": 3, "seg": "中", "lon": 68.20,  "kcu": 18.9, "deg": 5, "force": [208],
     "settle": "已开发建城", "aka": "盖章港", "note": "半座桥三号端枢纽；联拓第3分公司驻地，残臂勘探特许的文书口"},
    {"n": 14,  "arm": 2, "seg": "内", "lon": 205.30, "kcu": 10.9, "deg": 5, "force": [],
     "settle": "已开发建城", "aka": "账房",   "note": "联合拓殖集团总部（星域级巨企占位，卷五前不实体登场）"},
    {"n": 27,  "arm": 2, "seg": "中", "lon": 214.60, "kcu": 16.8, "deg": 5, "force": [],
     "settle": "已开发建城", "aka": "大庙",   "note": "星域级教团总部占位（名称待细纲，卷五前不实体登场）"},
    {"n": 447, "arm": 3, "seg": "尾", "lon": 194.60, "kcu": 36.20, "deg": 1, "force": [501],
     "settle": "已开发建城", "aka": "谷仓",   "note": "单出入星系（机制保险：三百年没人来）；主角阵营与土著母星系；官方目录除名·退化中"},
    {"n": 501, "arm": 3, "seg": "尾", "lon": 194.64, "kcu": 36.21, "deg": 5, "force": [447, 288, 337],
     "settle": "已开发建城", "aka": "矿口",   "note": "矿联母星系，残臂灰色枢纽；距谷仓 0.8 光年（2~3 级天然跳点链）"},
    {"n": 288, "arm": 3, "seg": "尾", "lon": 176.50, "kcu": 35.4, "deg": 4, "force": [501],
     "settle": "已开发建城", "aka": "兵站",   "note": "尾段驻防司令部驻地；经一跳连矿口"},
    {"n": 337, "arm": 3, "seg": "尾", "lon": 241.00, "kcu": 34.9, "deg": 2, "force": [501],
     "settle": "已开发建城", "aka": "九号地", "note": "联合体第9号庄园特许地所在星系（俗称随行星名）；矿联粮道咽喉，卷六舞台"},
]

ARM_BY_NO = {a["no"]: a for a in ARMS}
SETTLE_DEV, SETTLE_UND, SETTLE_HID, SETTLE_NONE = "已开发建城", "未开发·有标记", "未发现潜力", "非目标"


def sector_of(arm_no, lon):
    return ARM_BY_NO[arm_no]["code"] + str(int(lon // 60) + 1)


def addr_of(sysd):
    a = ARM_BY_NO[sysd["arm"]]
    return "%s·%s段·%s 扇区·联巡 %03d 号" % (a["name"], sysd["seg"], sysd["sector"], sysd["n"])


def xy(lon, kcu):
    t = math.radians(lon)
    return (kcu * math.cos(t), kcu * math.sin(t))


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def largest_remainder(total, weights):
    floors = {k: int(total * w) for k, w in weights.items()}
    rest = total - sum(floors.values())
    for k in sorted(weights, key=lambda k: (-(total * weights[k] - floors[k]), k))[:rest]:
        floors[k] += 1
    return floors


def build():
    rng = random.Random(SEED)
    overlay_ns = {o["n"] for o in OVERLAY}

    # 1) 底噪星系生成（臂内坐标：银经均匀 + 段带内距银心均匀）-------------------
    bg_count = largest_remainder(TOTAL - len(OVERLAY),
                                 {a["no"]: a["weight"] for a in ARMS})
    systems = {}
    for a in ARMS:
        seg_counts = largest_remainder(bg_count[a["no"]], SEG_SHARE)
        for seg, cnt in seg_counts.items():
            lo, hi = a["bands"][seg]
            for _ in range(cnt):
                s = {"n": None, "arm": a["no"], "seg": seg,
                     "lon": round(rng.uniform(0, 360), 2),
                     "kcu": round(rng.uniform(lo, hi), 2)}
                systems[id(s)] = s
    bg_list = [systems[k] for k in systems]

    # 2) 目录号分配（测绘史序：距银心近者先编；号池排除舞台星系既定号）-----------
    pool = [n for n in range(1, NUM_POOL_MAX + 1) if n not in overlay_ns]
    chosen = sorted(rng.sample(pool, len(bg_list)))
    bg_list.sort(key=lambda s: (s["kcu"] + rng.uniform(0, 3), s["lon"]))
    for s, n in zip(bg_list, chosen):
        s["n"] = n

    for o in OVERLAY:
        o = dict(o)
        systems[id(o)] = o
    all_list = [systems[k] for k in systems]
    for s in all_list:
        s["sector"] = sector_of(s["arm"], s["lon"])
        s["_xy"] = xy(s["lon"], s["kcu"])
    all_list.sort(key=lambda s: s["n"])
    by_n = {s["n"]: s for s in all_list}

    # 3) 邻接表 -----------------------------------------------------------------
    adj = {s["n"]: set() for s in all_list}
    deg_target = {o["n"]: o["deg"] for o in OVERLAY}

    # 度数上限：舞台星系=既定目标；底噪自然枢纽=6；其余底噪随机封顶 2 或 3（"常态 2~3"）
    bg_hubs = {s["n"] for s in rng.sample([s for s in bg_list if s["seg"] != "尾"], BG_HUB_COUNT)}
    normal_cap = {s["n"]: (2 if rng.random() < CAP2_P else 3) for s in bg_list}
    cap = {}
    for s in all_list:
        if s["n"] in deg_target:
            cap[s["n"]] = deg_target[s["n"]]
        elif s["n"] in bg_hubs:
            cap[s["n"]] = 6
        else:
            cap[s["n"]] = normal_cap[s["n"]]

    def add_link(u, v, force=False):
        """加边；默认两端都不得超上限（force 用于消除孤立点，允许溢出 1 条）。"""
        if u == v or v in adj[u]:
            return False
        if not force and (len(adj[u]) >= cap[u] or len(adj[v]) >= cap[v]):
            return False
        adj[u].add(v)
        adj[v].add(u)
        return True

    # 3a) 舞台星系强制连边（唯一允许跨臂的入口；双向声明的同一条边幂等）
    for o in OVERLAY:
        for v in o["force"]:
            assert v in by_n, "强制连边对象不存在：%d" % v
            add_link(o["n"], v, force=True)

    # 3b) 底噪星系按配额申请臂内近邻连边（常态 2~3；近邻满员则顺延次近邻）
    arm_members = {a["no"]: [s for s in all_list if s["arm"] == a["no"]] for a in ARMS}
    for s in sorted(bg_list, key=lambda x: x["n"]):
        members = [m for m in arm_members[s["arm"]] if m["n"] != s["n"]]
        members.sort(key=lambda m: (dist(s["_xy"], m["_xy"]), m["n"]))
        want = cap[s["n"]]
        got = 0
        for m in members:
            if got >= want:
                break
            if add_link(s["n"], m["n"]):
                got += 1

    # 3c) 舞台星系与底噪枢纽补足度数（臂内近邻填充；谷仓 deg=1 不补；近邻全满则对底噪强制）
    fill_ns = sorted(set(list(deg_target) + list(bg_hubs)))
    for n in fill_ns:
        s = by_n[n]
        target = cap[n]
        members = [m for m in arm_members[s["arm"]] if m["n"] != n]
        members.sort(key=lambda m: (dist(s["_xy"], m["_xy"]), m["n"]))
        for m in members:  # 常规填充（尊重双方上限）
            if len(adj[n]) >= target:
                break
            add_link(n, m["n"])
        for m in members:  # 兜底强制补足（只对底噪，避免把别的舞台星系顶爆）
            if len(adj[n]) >= target:
                break
            if m["n"] not in deg_target:
                add_link(n, m["n"], force=True)

    # 3d) 消除孤立点：就近挂到同臂最近邻（允许溢出）
    for s in sorted(bg_list, key=lambda x: x["n"]):
        if len(adj[s["n"]]) == 0:
            members = [m for m in arm_members[s["arm"]] if m["n"] != s["n"]]
            members.sort(key=lambda m: (dist(s["_xy"], m["_xy"]), m["n"]))
            add_link(s["n"], members[0]["n"], force=True)

    # 3e) 单出入降级：度数 2 的底噪拆掉较长边 → 度数 1（保护舞台星系与要道端点）
    singles = []
    seg_pref = {"尾": 0, "中": 1, "内": 2}
    candidates = [s for s in bg_list
                  if len(adj[s["n"]]) == 2
                  and any(v not in deg_target for v in adj[s["n"]])]
    candidates.sort(key=lambda s: (seg_pref[s["seg"]], rng.random()))
    for s in candidates:
        if len(singles) >= SINGLE_TARGET:
            break
        drop = None
        for v in sorted(adj[s["n"]], key=lambda v: (dist(s["_xy"], by_n[v]["_xy"]), v)):
            if v not in deg_target and len(adj[v]) >= 3:
                drop = v
                break
        if drop is not None:
            adj[s["n"]].discard(drop)
            adj[drop].discard(s["n"])
            singles.append(s["n"])

    # 4) 殖民三层分配 ------------------------------------------------------------
    seg_dev_w = {"内": 0.30, "中": 0.11, "尾": 0.03}
    seg_und_w = {"内": 0.38, "中": 0.45, "尾": 0.30}
    seg_hid_w = {"内": 0.08, "中": 0.28, "尾": 0.58}
    for s in bg_list:
        d = min(len(adj[s["n"]]), 4)
        s["_dev"] = rng.random() * seg_dev_w[s["seg"]] * (1 + 0.15 * d)
        s["_und"] = rng.random() * seg_und_w[s["seg"]]
        s["_hid"] = rng.random() * seg_hid_w[s["seg"]]
    ov_dev = sum(1 for o in OVERLAY if o["settle"] == SETTLE_DEV)
    ov_und = sum(1 for o in OVERLAY if o["settle"] == SETTLE_UND)
    ov_hid = sum(1 for o in OVERLAY if o["settle"] == SETTLE_HID)
    q_dev = int(round(COLONY_TOTAL * COLONY_RATIO[0])) - ov_dev
    q_und = int(round(COLONY_TOTAL * COLONY_RATIO[1])) - ov_und
    q_hid = (COLONY_TOTAL - ov_dev - ov_und - ov_hid) - q_dev - q_und
    rest = sorted(bg_list, key=lambda s: (-s["_dev"], s["n"]))
    dev_set = {s["n"] for s in rest[:q_dev]}
    rest = [s for s in rest[q_dev:]]
    rest.sort(key=lambda s: (-s["_und"], s["n"]))
    und_set = {s["n"] for s in rest[:q_und]}
    rest = [s for s in rest[q_und:]]
    rest.sort(key=lambda s: (-s["_hid"], s["n"]))
    hid_set = {s["n"] for s in rest[:q_hid]}
    for s in bg_list:
        s["settle"] = (SETTLE_DEV if s["n"] in dev_set else
                       SETTLE_UND if s["n"] in und_set else
                       SETTLE_HID if s["n"] in hid_set else SETTLE_NONE)

    # 5) 汇总与校验 --------------------------------------------------------------
    out_systems = []
    for s in all_list:
        entry = {"n": s["n"], "arm": s["arm"], "seg": s["seg"], "sector": s["sector"],
                 "lon": s["lon"], "kcu": s["kcu"],
                 "links": sorted(adj[s["n"]]), "settle": s["settle"],
                 "stage": s["n"] in overlay_ns}
        if entry["stage"]:
            o = by_n[s["n"]]
            entry["addr"] = addr_of(s)
            entry["aka"] = o["aka"]
            entry["note"] = o["note"]
        else:
            entry["aka"] = ""
            entry["note"] = ""   # 备注空位（正文/世界书登记时回填）
        out_systems.append(entry)

    corridor_edges = {frozenset((c["a"], c["b"])) for c in CORRIDORS}
    cross_edges = set()
    for e in out_systems:
        for v in e["links"]:
            if by_n[v]["arm"] != e["arm"]:
                cross_edges.add(frozenset((e["n"], v)))
    # 断言 1/2：跨臂连边与要道清单逐条对应、总数一致
    assert cross_edges == corridor_edges and len(cross_edges) == len(CORRIDORS), \
        "跨臂连边与要道清单不一致：%d vs %d" % (len(cross_edges), len(CORRIDORS))
    band_map = {"内段": "内", "中段": "中", "尾段": "尾"}
    for c in CORRIDORS:
        # 断言 3：要道两端段位符合内/中/尾分布规则
        assert by_n[c["a"]]["seg"] == band_map[c["band"]] and by_n[c["b"]]["seg"] == band_map[c["band"]], \
            "要道段位不符：%s" % c["formal"]
    # 断言 4：谷仓单出入且唯一连边为臂内邻系
    g = by_n[447]
    assert len(adj[447]) == 1 and 501 in adj[447] and by_n[501]["arm"] == g["arm"], "谷仓必须单出入（仅连矿口）"
    for o in OVERLAY:
        assert len(adj[o["n"]]) == o["deg"], "舞台星系 %d 度数 %d != 目标 %d" % (
            o["n"], len(adj[o["n"]]), o["deg"])
    for e in out_systems:  # 对称性与自环
        assert e["n"] not in e["links"]
        for v in e["links"]:
            assert e["n"] in adj[v]

    deg_hist = {}
    for e in out_systems:
        deg_hist[len(e["links"])] = deg_hist.get(len(e["links"]), 0) + 1
    n_dev = sum(1 for e in out_systems if e["settle"] == SETTLE_DEV)
    n_und = sum(1 for e in out_systems if e["settle"] == SETTLE_UND)
    n_hid = sum(1 for e in out_systems if e["settle"] == SETTLE_HID)
    colony = n_dev + n_und + n_hid
    assert 1600 <= len(out_systems) <= 1800, "星系总数越界"
    assert 320 <= colony <= 380, "殖民星级目标总量越界"
    for got, want in zip((n_dev / colony, n_und / colony, n_hid / colony), COLONY_RATIO):
        assert abs(got - want) <= 0.02, "三层比例偏差超 2 个百分点"

    arm_counts = {a["no"]: sum(1 for e in out_systems if e["arm"] == a["no"]) for a in ARMS}
    seg_counts = {}
    for e in out_systems:
        seg_counts[e["seg"]] = seg_counts.get(e["seg"], 0) + 1
    stats = {
        "total": len(out_systems),
        "per_arm": {("%d-%s" % (a["no"], a["name"])): arm_counts[a["no"]] for a in ARMS},
        "per_segment": seg_counts,
        "degree_hist": {str(k): deg_hist[k] for k in sorted(deg_hist)},
        "single_exit_count": deg_hist.get(1, 0),
        "hub_count_5_6": deg_hist.get(5, 0) + deg_hist.get(6, 0),
        "colony_total": colony,
        "colony_dev": n_dev, "colony_undev": n_und, "colony_hidden": n_hid,
        "colony_ratio": [round(n_dev / colony, 3), round(n_und / colony, 3), round(n_hid / colony, 3)],
        "stage_systems": len(OVERLAY),
        "corridors": len(CORRIDORS),
        "corridor_dist": {"内段": sum(1 for c in CORRIDORS if c["band"] == "内段"),
                          "中段": sum(1 for c in CORRIDORS if c["band"] == "中段"),
                          "尾段": sum(1 for c in CORRIDORS if c["band"] == "尾段")},
    }
    return out_systems, stats


def main():
    out_systems, stats = build()
    doc = {
        "meta": {
            "title": "《模拟人生2200》河系星表（star-registry）",
            "generator": "tools/gen-star-registry.py",
            "seed": SEED,
            "generated": GENERATED_DATE,
            "reproducible": True,
            "usage": "重跑可复现；修改 OVERLAY/CORRIDORS 后重生成；舞台星系须先在 bible/worldbook/galaxy-map.md 舞台登记表立项",
            "scale": {"unit": "kcu（千巡航单位）", "1 kcu": "约 1000 光年", "银河直径": "约 9 万光年",
                      "距银心范围": "4~43 kcu"},
            "sector_prefix": {"1": "SC（盾牌-半人马）", "2": "SG（人马）", "3": "N（矩尺）", "4": "P（英仙）"},
            "settle_legend": {"已开发建城": "殖民星级目标·已开发（约 15%）",
                              "未开发·有标记": "殖民星级目标·未开发，有据点或勘测标记（约 40%）",
                              "未发现潜力": "殖民星级目标·未发现（作者底账，正文内未测绘，约 45%）",
                              "非目标": "无殖民价值的底噪星系（多数一笔带过或不出场）"},
            "corridor_policy": "跨臂连边仅限 corridors 清单（断言强制）；尾段默认 0 条",
            "extragalactic": {"name": "河外一号群（占位）", "status": "未开发",
                              "policy": "卷六前不开放；正文进入前须先在 galaxy-map.md 立项", "systems": 0},
        },
        "corridors": [
            {"formal": c["formal"], "aka": c["aka"], "band": c["band"],
             "a": c["a"], "a_addr": "%s·%s段·%s" % (ARM_BY_NO[by_arm(c["a"])]["name"],
                                                     seg_of_n(c["a"]), sector_by_n(c["a"])),
             "b": c["b"], "b_addr": "%s·%s段·%s" % (ARM_BY_NO[by_arm(c["b"])]["name"],
                                                     seg_of_n(c["b"]), sector_by_n(c["b"])),
             "status": c["status"], "note": c["note"]}
            for c in CORRIDORS
        ],
        "systems": out_systems,
        "stats": stats,
    }
    # corridors 的 addr 组装需要 nodes；这里用 overlay 元数据重建（编号在 OVERLAY 内）
    ov = {o["n"]: o for o in OVERLAY}
    for c in doc["corridors"]:
        for end in ("a", "b"):
            o = ov[c[end]]
            c[end + "_addr"] = "%s·%s段·%s 扇区·联巡 %03d 号（俗称“%s”）" % (
                ARM_BY_NO[o["arm"]]["name"], o["seg"], sector_of(o["arm"], o["lon"]), o["n"],
                o["aka"])
    out_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                            "state", "star-registry.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("written:", out_path)
    print(json.dumps(stats, ensure_ascii=False, indent=2))


# —— corridors 组装用的小工具（依赖 OVERLAY 元数据，不依赖生成结果） ——
def by_arm(n):
    return {o["n"]: o["arm"] for o in OVERLAY}[n]


def seg_of_n(n):
    return {o["n"]: o["seg"] for o in OVERLAY}[n]


def sector_by_n(n):
    o = {o["n"]: o for o in OVERLAY}[n]
    return sector_of(o["arm"], o["lon"]) + " 扇区"


if __name__ == "__main__":
    main()
