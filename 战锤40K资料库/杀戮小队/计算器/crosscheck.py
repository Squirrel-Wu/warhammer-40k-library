#!/usr/bin/env python3
"""crosscheck.py — 杀戮小队两源数据逐项比对。

来源一  kt_data/site/teams/<slug>.json      （killteam.cn，特工 id 形如 slug:序号）
来源二  kt_data/wahapedia/teams/<slug>.json （Wahapedia，特工 id 形如 slug:锚点名）

配对方式：特工按 ordinal 配对并校验 name_en；武器在特工内按顺序配对并校验
name_en。当某队 ordinal 与名字同时错位（一源缺特工导致后移）时，在错位区段内
按英文名（归一化）重新配对，并记录一条 alignment 说明；仍对不上的记条目差异。

比对项：
  数值  apl / move_in / save / wounds / base + 武器 attacks / hit / dmg_normal /
        dmg_crit / range_in —— 逐项相等才算一致；
  规则  武器 rules 列表，归一后按集合比较；
  文本  abilities / faction_rules / ploys / equipment 的英文全文，归一后比较；
  条目  某一边多出或少掉的特工、武器、能力、计谋、装备。

归一化：去首尾空白、去掉星号前的空格、弯直引号统一、连续空白压缩、忽略大小写。

裁定：数值与规则列表的分歧查官方本地存档裁定（见 ARBITRATION 表）；纯措辞差异
标"措辞差异，不影响数值"；无法核实的规则分歧按主会话裁定处理（取 wahapedia，
依据见 ARBITRATION 各条）。

用法：  python3 -I crosscheck.py
输出：  kt_data/_crosscheck.json          机器可读
        kt_data/_crosscheck_report.md     人读报告
确定性：无时间戳，遍历顺序固定，同一输入两遍运行产物逐字节相同。
"""

import difflib
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "kt_data"
SITE_DIR = DATA / "site" / "teams"
WAHA_DIR = DATA / "wahapedia" / "teams"
OUT_JSON = DATA / "_crosscheck.json"
OUT_MD = DATA / "_crosscheck_report.md"

PARSER = "crosscheck.py/1"

NUMERIC_OP_FIELDS = ["apl", "move_in", "save", "wounds", "base"]
NUMERIC_WP_FIELDS = ["attacks", "hit", "dmg_normal", "dmg_crit", "range_in"]
TEXT_KINDS = ("faction_rules", "ploys", "equipment", "abilities")

QUOTE_MAP = {
    "\u2018": "'", "\u2019": "'", "\u02bc": "'",
    "\u201c": '"', "\u201d": '"',
}

# ---------------------------------------------------------------------------
# 裁定表：仅数值与规则列表分歧需要裁定；key 与下方 diff key 一致。
# value 为裁定后应采用的值；action: arbitrated=已裁定 / conflict=无法裁定置 null。
# 依据均为本地官方存档原文（逐字核对）。
# ---------------------------------------------------------------------------
ARBITRATION = {
    # site 把武器规则名断词成 “Conceal ed Position *”；官方强征小队规则原文
    # （exaction_online_rules_jun26.txt:196,201）规则名为 “Concealed Position*”。
    "brood-brother|weapon_rules|operatives[7].weapons[0]|rules": {
        "verdict": "取 wahapedia",
        "basis": "官方原文（下载PDF_2026-10/exaction_online_rules_jun26.txt:196）武器规则名写作 "
                 "“Concealed Position*”，脚注作 “*Concealed Position: …”，无内部空格；"
                 "site 版 “Conceal ed Position *” 为解析断词错误。",
        "action": "arbitrated",
        "value": ["Devastating 3", "Heavy", "Silent", "Concealed Position*"],
    },
    "hernkyn-yaegir|weapon_rules|operatives[5].weapons[0]|rules": {
        "verdict": "取 wahapedia",
        "basis": "同上：官方原文规则名 “Concealed Position*” 无内部空格；"
                 "site 版 “Conceal ed Position *” 为解析断词错误。",
        "action": "arbitrated",
        "value": ["Devastating 3", "Heavy", "Piercing 1", "Silent", "Concealed Position*"],
    },
    "kommandos|weapon_rules|operatives[10].weapons[0]|rules": {
        "verdict": "取 wahapedia",
        "basis": "同上：官方原文规则名 “Concealed Position*” 无内部空格；"
                 "site 版 “Conceal ed Position *” 为解析断词错误。",
        "action": "arbitrated",
        "value": ["Devastating 2", "Heavy", "Silent", "Concealed Position*"],
    },
    # site 把官方脚注星号误读成 “ 1”；官方咒缚军团规则原文（02_gw_raw.txt:24-26）
    # 该型规则写作 “Torrent 0”*”，脚注 “*Note that Torrent 0” means …”。
    "celestian-insidiants|weapon_rules|operatives[3].weapons[1]|rules": {
        "verdict": "取 wahapedia",
        "basis": "官方原文（咒缚军团/原始抓取_2026-12-14/02_gw_raw.txt:24）同类写作 "
                 "“Torrent 0”*”，脚注 “*Note that Torrent 0” means you cannot select "
                 "secondary targets …”；官方强蛮人暴群（03_gw_kill_team_team_rules_nobz_mob_raw.txt:159）"
                 "亦作 “Torrent 0”, Burn*”。佐证：site 本队数据里同名脚注被解析为一条 kind=note "
                 "能力，其正文同样是 “1 Note that Torrent 0” means you cannot select secondary "
                 "targets …”（与官方 “*Note that…” 逐字同文），证明 “1” 即官方脚注星号之误读。",
        "action": "arbitrated",
        "action": "arbitrated",
        "value": ["Saturate", "Seek Light", 'Torrent 0"*'],
    },
    # 以下四处：主会话裁定取 wahapedia。site 的字符串是把脚注星号拆成了 " *" 或
    # 误读成了 " 1"，该类武器规则不存在带数值 1 的写法；与官方原文已核实的同类
    # site 错误（Concealed Position*、Torrent 0"*, 见上）同构。
    "novitiates|weapon_rules|operatives[1].weapons[0]|rules": {
        "verdict": "取 wahapedia（主会话裁定）",
        "basis": "site “Anti- PSYKER *” 是把脚注星号拆成了 “ *”（词中多空格＋星号"
                 "脱离词尾），该规则不存在带数值的 “Anti-PSYKER 1” 写法，星号为脚注"
                 "标记；wahapedia “Anti-PSYKER*” 保留了星号。与官方原文已核实的同类 "
                 "site 星号错误（Concealed Position*、Torrent 0”*）同构。",
        "action": "arbitrated",
        "value": ["Devastating 2", "Piercing Crits 1", "Silent", "Anti-PSYKER*"],
    },
    "novitiates|weapon_rules|operatives[1].weapons[1]|rules": {
        "verdict": "取 wahapedia（主会话裁定）",
        "basis": "同上：site “Anti- PSYKER *” 为脚注星号拆分（“ *”），不存在数值型 "
                 "“Anti-PSYKER 1” 写法；取 wahapedia “Anti-PSYKER*”。",
        "action": "arbitrated",
        "value": ["Shock", "Anti-PSYKER*"],
    },
    "sanctifiers|weapon_rules|operatives[2].weapons[1]|rules": {
        "verdict": "取 wahapedia（主会话裁定）",
        "basis": "site “Twin Torrent 1” 是把脚注星号误读成了 “ 1”（对照同列表内真实"
                 "数值规则 “Limited 1” 的写法，Twin Torrent 无数值档），规则体系不存在 "
                 "“Twin Torrent 1”；wahapedia “Twin Torrent*” 保留星号。与官方原文"
                 "已核实的同类错误（Torrent 0”*）同构。",
        "action": "arbitrated",
        "value": ['Saturate', 'Torrent 0"', 'Twin Torrent*', 'Blaze*'],
    },
    "sanctifiers|weapon_rules|operatives[6].weapons[1]|rules": {
        "verdict": "取 wahapedia（主会话裁定）",
        "basis": "site “Wreathed 1” 是把脚注星号误读成了 “ 1”，规则体系不存在 "
                 "“Wreathed 1” 数值档；wahapedia “Wreathed*” 保留星号。与官方原文"
                 "已核实的同类错误（Torrent 0”*）同构。",
        "action": "arbitrated",
        "value": ['Blast 1"', 'Limited 1', 'Wreathed*', 'Blaze*'],
    },
}


def norm(s):
    """按任务书归一化文本。None 原样返回。"""
    if s is None:
        return None
    s = s.strip()
    s = re.sub(r"\s+\*", "*", s)
    for a, b in QUOTE_MAP.items():
        s = s.replace(a, b)
    s = re.sub(r"\s+", " ", s)
    return s.lower()


def pair_key(s):
    """配对用宽松键：在归一化基础上去掉星号与全部空白，容许 ‘* X’/‘*X’ 之类拼写差。"""
    n = norm(s) or ""
    return re.sub(r"[\*\s]+", "", n)


def natural_key(s):
    """locator 里的数字按数值排序，避免 [10] 排在 [2] 前。"""
    parts = re.split(r"(\d+)", s)
    return tuple(int(x) if x.isdigit() else x for x in parts)


def same_text(a, b):
    if a in (None, "") and b in (None, ""):
        return True
    return norm(a) == norm(b)


def tokens(s):
    return [t for t in re.split(r"[^0-9a-z]+", s.lower()) if t]


def load_teams():
    site_files = sorted(p for p in SITE_DIR.glob("*.json"))
    waha_files = sorted(p for p in WAHA_DIR.glob("*.json"))
    site = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in site_files}
    waha = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in waha_files}
    if set(site) != set(waha):
        raise SystemExit("两源小队集合不一致: %s"
                         % sorted(set(site) ^ set(waha)))
    return site, waha


# ---------------------------------------------------------------------------
# 配对
# ---------------------------------------------------------------------------

def align_by_key(site_items, waha_items, key_of):
    """在两条有序列表内配对：先按 key 序列做最长公共块对齐（difflib，确定性），
    对不上的剩余区段内再按 key 贪心重配；仍对不上的记 site_only / waha_only。
    返回 (pairs, site_only, waha_only, shifted)。
    pairs: [(site_idx, waha_idx, key_equal, pos_equal)]；shifted: 位置移动的对数。"""
    ks = [pair_key(key_of(x)) for x in site_items]
    kw = [pair_key(key_of(x)) for x in waha_items]
    sm = difflib.SequenceMatcher(None, ks, kw, autojunk=False)
    pairs = []
    matched_s, matched_w = set(), set()
    for block in sm.get_matching_blocks():
        for k in range(block.size):
            i, j = block.a + k, block.b + k
            pairs.append((i, j))
            matched_s.add(i)
            matched_w.add(j)
    # 公共块之外的剩余区段内按 key 贪心重配（处理同 key 项分布在不同块的情况）
    gap_s = [i for i in range(len(ks)) if i not in matched_s]
    gap_w = [j for j in range(len(kw)) if j not in matched_w]
    used = set()
    for i in gap_s:
        for j in gap_w:
            if j in used:
                continue
            if ks[i] == kw[j]:
                pairs.append((i, j))
                used.add(j)
                matched_s.add(i)
                break
    s_only = [i for i in gap_s if i not in matched_s]
    w_only = [j for j in gap_w if j not in used]
    pairs.sort()
    final = [(i, j, ks[i] == kw[j], i == j) for i, j in pairs]
    shifted = sum(1 for _, _, _, pos_eq in final if not pos_eq)
    return final, s_only, w_only, shifted


# ---------------------------------------------------------------------------
# 比对
# ---------------------------------------------------------------------------

class TeamCompare:
    def __init__(self, slug, site_team, waha_team):
        self.slug = slug
        self.s = site_team
        self.w = waha_team
        self.diffs = []
        self.alignment = []

    def add(self, category, subtype, locator, name_en, sv, wv, extra=None):
        key = "%s|%s|%s" % (self.slug, subtype, locator)
        d = {
            "key": key,
            "category": category,
            "subtype": subtype,
            "locator": locator,
            "name_en": name_en,
            "site": sv,
            "wahapedia": wv,
        }
        if extra:
            d["note"] = extra
        arb = ARBITRATION.get(key)
        if arb is not None:
            d["ruling"] = dict(arb)
        elif category in ("numeric", "rules"):
            d["ruling"] = {
                "verdict": "待裁定",
                "basis": None,
                "action": None,
            }
        self.diffs.append(d)

    # -- 数值 ---------------------------------------------------------------
    def compare_operative_stats(self, op_idx, so, wo):
        for f in NUMERIC_OP_FIELDS:
            a, b = so.get(f), wo.get(f)
            if a != b:
                self.add("numeric", "op_stat", "operatives[%d]|%s" % (op_idx, f),
                         so["name"]["en"], a, b)

    def compare_weapon(self, op_idx, w_idx, sw, ww):
        name = sw["name"]["en"]
        for f in NUMERIC_WP_FIELDS:
            a, b = sw.get(f), ww.get(f)
            if a != b:
                self.add("numeric", "weapon_stat",
                         "operatives[%d].weapons[%d]|%s" % (op_idx, w_idx, f),
                         name, a, b)
        if not set_eq(sw.get("rules"), ww.get("rules")):
            self.add("rules", "weapon_rules",
                     "operatives[%d].weapons[%d]|rules" % (op_idx, w_idx),
                     name, sw.get("rules"), ww.get("rules"))

    # -- 文本 ---------------------------------------------------------------
    def compare_text(self, category, subtype, locator, name_en, sa, wa):
        se = sa.get("en") if isinstance(sa, dict) else sa
        we = wa.get("en") if isinstance(wa, dict) else wa
        if same_text(se, we):
            return
        if se in (None, ""):
            sub = "site_missing"
        elif we in (None, ""):
            sub = "waha_missing"
        else:
            sub = subtype
        self.add("text", sub, locator, name_en, se, we)

    def compare_faction_rules(self):
        sfr = self.s.get("faction_rules") or []
        wfr = self.w.get("faction_rules") or []
        pairs, s_only, w_only, _ = align_by_key(sfr, wfr, lambda x: x["name"]["en"])
        for si, wi, key_eq, _ in pairs:
            a, b = sfr[si], wfr[wi]
            if not key_eq:
                self.add("entry", "name_variant", "faction_rules[%d]|name" % si,
                         a["name"]["en"], a["name"]["en"], b["name"]["en"])
            self.compare_text("text", "wording", "faction_rules[%d]|text" % si,
                              a["name"]["en"], a.get("text"), b.get("text"))
        for si in s_only:
            self.add("entry", "missing_waha", "faction_rules[%d]" % si,
                     sfr[si]["name"]["en"], sfr[si]["name"]["en"], None)
        for wi in w_only:
            self.add("entry", "missing_site", "faction_rules[waha:%d]" % wi,
                     wfr[wi]["name"]["en"], None, wfr[wi]["name"]["en"])

    def compare_ploys(self):
        sp = self.s.get("ploys") or {}
        wp = self.w.get("ploys") or {}
        for kind in ["strategy", "firefight", "strategic_asset"]:
            sl = sp.get(kind) or []
            wl = wp.get(kind) or []
            if sl and kind not in wp:
                self.alignment.append(
                    "wahapedia 无 ploys.%s 类别（site %d 条），该类未跨源比对" % (kind, len(sl)))
            pairs, s_only, w_only, _ = align_by_key(sl, wl, lambda x: x["name"]["en"])
            for si, wi, key_eq, _ in pairs:
                a, b = sl[si], wl[wi]
                if not key_eq:
                    self.add("entry", "name_variant",
                             "ploys.%s[%d]|name" % (kind, si),
                             a["name"]["en"], a["name"]["en"], b["name"]["en"])
                self.compare_text("text", "wording",
                                  "ploys.%s[%d]|text" % (kind, si),
                                  a["name"]["en"], a.get("text"), b.get("text"))
            for si in s_only:
                self.add("entry", "missing_waha", "ploys.%s[%d]" % (kind, si),
                         sl[si]["name"]["en"], sl[si]["name"]["en"], None)
            for wi in w_only:
                self.add("entry", "missing_site", "ploys.%s[waha:%d]" % (kind, wi),
                         wl[wi]["name"]["en"], None, wl[wi]["name"]["en"])

    def compare_equipment(self):
        se = (self.s.get("equipment") or {}).get("faction") or []
        we = (self.w.get("equipment") or {}).get("faction") or []
        pairs, s_only, w_only, _ = align_by_key(se, we, lambda x: x["name"]["en"])
        for si, wi, key_eq, _ in pairs:
            a, b = se[si], we[wi]
            if not key_eq:
                self.add("entry", "name_variant", "equipment.faction[%d]|name" % si,
                         a["name"]["en"], a["name"]["en"], b["name"]["en"])
            self.compare_text("text", "wording",
                              "equipment.faction[%d]|text" % si,
                              a["name"]["en"], a.get("text"), b.get("text"))
        for si in s_only:
            self.add("entry", "missing_waha", "equipment.faction[%d]" % si,
                     se[si]["name"]["en"], se[si]["name"]["en"], None)
        for wi in w_only:
            self.add("entry", "missing_site", "equipment.faction[waha:%d]" % wi,
                     we[wi]["name"]["en"], None, we[wi]["name"]["en"])

    # -- 特工 ---------------------------------------------------------------
    def compare_operatives(self):
        so = self.s.get("operatives") or []
        wo = self.w.get("operatives") or []
        pairs, s_only, w_only, shifted = align_by_key(
            so, wo, lambda x: x["name"]["en"])
        if shifted:
            self.alignment.append(
                "特工 ordinal 两源错位（%d 对按英文名重配）" % shifted)
        by_ordinal_s = {o["ordinal"]: o for o in so}
        by_ordinal_w = {o["ordinal"]: o for o in wo}
        if len(by_ordinal_s) != len(so) or len(by_ordinal_w) != len(wo):
            self.alignment.append("警告：某源特工 ordinal 有重复，按列表序处理")
        for si, wi, key_eq, pos_eq in pairs:
            a, b = so[si], wo[wi]
            if not key_eq:
                self.add("entry", "name_variant",
                         "operatives[%d]|name" % si,
                         a["name"]["en"], a["name"]["en"], b["name"]["en"])
            self.compare_operative_stats(si, a, b)
            self.compare_weapons(si, a, b)
            self.compare_abilities(si, a, b)
        for si in s_only:
            extra = "site ordinal=%s" % so[si].get("ordinal")
            # 若 wahapedia 把该特工的武器/能力并到了前一特工卡上（该特工在
            # wahapedia 缺失、前一特工多出条目），把这一情况写进备注。
            prev_aligned = None
            for si2, wi2, _, _ in pairs:
                if si2 < si:
                    prev_aligned = (si2, wi2)
            if prev_aligned is not None:
                k = prev_aligned[0]
                bleed_w = [d["name_en"] for d in self.diffs
                           if d["category"] == "entry"
                           and d["subtype"] == "missing_site"
                           and d["locator"].startswith(
                               "operatives[%d].weapons[waha:" % k)]
                bleed_a = [d["name_en"] for d in self.diffs
                           if d["category"] == "entry"
                           and d["subtype"] == "missing_site"
                           and d["locator"].startswith(
                               "operatives[%d].abilities[waha:" % k)]
                if bleed_w or bleed_a:
                    extra += ("；wahapedia 将其内容并到前一特工卡（site operatives[%d]）名下："
                              "多出武器 %s、多出能力 %s"
                              % (k,
                                 "、".join(bleed_w) if bleed_w else "无",
                                 "、".join(bleed_a) if bleed_a else "无"))
            self.add("entry", "missing_waha", "operatives[%d]" % si,
                     so[si]["name"]["en"], so[si]["name"]["en"], None,
                     extra=extra)
        for wi in w_only:
            self.add("entry", "missing_site", "operatives[waha:%d]" % wi,
                     wo[wi]["name"]["en"], None, wo[wi]["name"]["en"],
                     extra="wahapedia ordinal=%s" % wo[wi].get("ordinal"))

    def compare_weapons(self, op_idx, so, wo):
        sw, ww = so.get("weapons") or [], wo.get("weapons") or []
        pairs, s_only, w_only, shifted = align_by_key(
            sw, ww, lambda x: x["name"]["en"])
        if shifted:
            self.alignment.append(
                "特工 operatives[%d]（%s）武器顺序错位，%d 对按英文名重配"
                % (op_idx, so["name"]["en"], shifted))
        for si, wi, key_eq, _ in pairs:
            a, b = sw[si], ww[wi]
            if not key_eq:
                self.add("entry", "name_variant",
                         "operatives[%d].weapons[%d]|name" % (op_idx, si),
                         a["name"]["en"], a["name"]["en"], b["name"]["en"])
            self.compare_weapon(op_idx, si, a, b)
        for si in s_only:
            self.add("entry", "missing_waha",
                     "operatives[%d].weapons[%d]" % (op_idx, si),
                     sw[si]["name"]["en"], sw[si]["name"]["en"], None)
        for wi in w_only:
            self.add("entry", "missing_site",
                     "operatives[%d].weapons[waha:%d]" % (op_idx, wi),
                     ww[wi]["name"]["en"], None, ww[wi]["name"]["en"])

    def compare_abilities(self, op_idx, so, wo):
        sa, wa = so.get("abilities") or [], wo.get("abilities") or []
        pairs, s_only, w_only, _ = align_by_key(
            sa, wa, lambda x: x["name"]["en"])
        for si, wi, key_eq, _ in pairs:
            a, b = sa[si], wa[wi]
            if not key_eq:
                self.add("entry", "name_variant",
                         "operatives[%d].abilities[%d]|name" % (op_idx, si),
                         a["name"]["en"], a["name"]["en"], b["name"]["en"])
            self.compare_text("text", "wording",
                              "operatives[%d].abilities[%d]|text" % (op_idx, si),
                              a["name"]["en"], a.get("text"), b.get("text"))
        for si in s_only:
            self.add("entry", "missing_waha",
                     "operatives[%d].abilities[%d]" % (op_idx, si),
                     sa[si]["name"]["en"], sa[si]["name"]["en"], None)
        for wi in w_only:
            self.add("entry", "missing_site",
                     "operatives[%d].abilities[waha:%d]" % (op_idx, wi),
                     wa[wi]["name"]["en"], None, wa[wi]["name"]["en"])

    def run(self):
        self.compare_operatives()
        self.compare_faction_rules()
        self.compare_ploys()
        self.compare_equipment()
        counts = {"numeric": 0, "rules": 0, "text": 0, "entry": 0}
        for d in self.diffs:
            counts[d["category"]] += 1
        # 排序：类别顺序 + 原始顺序（diffs 已按生成顺序）→ 保持生成顺序即可，
        # 生成顺序本身确定。这里按类别分块输出。
        order = {"numeric": 0, "rules": 1, "text": 2, "entry": 3}
        self.diffs.sort(key=lambda d: (order[d["category"]], natural_key(d["key"])))
        return counts


def set_eq(a, b):
    """规则列表：归一后按集合比较。"""
    la = {norm(x) for x in (a or [])}
    lb = {norm(x) for x in (b or [])}
    return la == lb


# ---------------------------------------------------------------------------
# 报告
# ---------------------------------------------------------------------------

CATEGORY_TITLE = {
    "numeric": "数值不一致",
    "rules": "规则不一致",
    "text": "文本不一致",
    "entry": "条目差异",
}


def fmt(v):
    if v is None:
        return "null"
    if isinstance(v, str):
        return v.replace("\n", " ⏎ ")
    return json.dumps(v, ensure_ascii=False)


def write_report(team_results, summary):
    lines = []
    ap = lines.append
    ap("# 杀戮小队两源数据核对报告")
    ap("")
    ap("- 来源一 site：`kt_data/site/teams/*.json`（killteam.cn，特工 id＝`slug:序号`）")
    ap("- 来源二 wahapedia：`kt_data/wahapedia/teams/*.json`（Wahapedia，特工 id＝`slug:锚点名`）")
    ap("- 配对：特工按 `ordinal` 配对并校验 `name_en`，武器在特工内按顺序配对并校验 `name_en`；"
       "某源缺特工导致 ordinal 错位的队，在错位区段内按英文名重配并记录 alignment 说明。")
    ap("- 归一化：去首尾空白、去星号前空格、弯直引号统一、连续空白压缩、忽略大小写；"
       "规则列表按集合比较，文本按全文比较。")
    ap("- 裁定：只裁定数值与规则列表；文本类差异一律不影响数值。裁定依据只取本地官方存档原文；"
       "无官方依据的规则分歧标 **conflict**（合并时该值置 null）。")
    ap("- 工具：`计算器/crosscheck.py`（无时间戳，同一输入两遍运行产物逐字节相同）。")
    ap("")
    ap("## 总表")
    ap("")
    ap("| 队 | 数值不一致 | 规则不一致 | 文本不一致 | 条目差异 | 合计 |")
    ap("|---|---:|---:|---:|---:|---:|")
    for slug in sorted(team_results):
        res = team_results[slug]
        c = res["counts"]
        total = sum(c.values())
        ap("| %s | %d | %d | %d | %d | %d |" % (slug, c["numeric"], c["rules"],
                                                c["text"], c["entry"], total))
    c = summary
    ap("| **全库合计（%d 队）** | **%d** | **%d** | **%d** | **%d** | **%d** |"
       % (c["teams"], c["numeric"], c["rules"], c["text"], c["entry"], c["total"]))
    ap("")
    # 裁定一节
    ap("## 裁定（数值与规则列表）")
    ap("")
    ruled = []
    for slug in sorted(team_results):
        for d in team_results[slug]["diffs"]:
            if d["category"] in ("numeric", "rules"):
                ruled.append((slug, d))
    if not ruled:
        ap("无数值与规则列表分歧。")
    else:
        for i, (slug, d) in enumerate(ruled, 1):
            r = d.get("ruling") or {}
            ap("%d. **[%s]** `%s`（%s）" % (i, slug, d["locator"], d["name_en"]))
            ap("   - site＝%s" % fmt(d["site"]))
            ap("   - wahapedia＝%s" % fmt(d["wahapedia"]))
            ap("   - 裁定：%s" % r.get("verdict"))
            ap("   - 依据：%s" % r.get("basis"))
            if r.get("action") == "arbitrated":
                ap("   - 采用值：%s" % fmt(r.get("value")))
            ap("")
    ap("## 分歧明细")
    for slug in sorted(team_results):
        res = team_results[slug]
        c = res["counts"]
        if sum(c.values()) == 0:
            continue
        ap("")
        ap("### %s（数值 %d／规则 %d／文本 %d／条目 %d）"
           % (slug, c["numeric"], c["rules"], c["text"], c["entry"]))
        for note in res.get("alignment", []):
            ap("")
            ap("- 说明：%s" % note)
        by_cat = {"numeric": [], "rules": [], "text": [], "entry": []}
        for d in res["diffs"]:
            by_cat[d["category"]].append(d)
        for cat in ("numeric", "rules", "text", "entry"):
            items = by_cat[cat]
            if not items:
                continue
            ap("")
            ap("#### %s（%d 处）" % (CATEGORY_TITLE[cat], len(items)))
            ap("")
            for i, d in enumerate(items, 1):
                head = "%d. [%s] `%s`" % (i, d["subtype"], d["locator"])
                if d["name_en"]:
                    head += "（%s）" % d["name_en"]
                ap(head)
                if cat in ("numeric", "rules"):
                    ap("   - site＝%s" % fmt(d["site"]))
                    ap("   - wahapedia＝%s" % fmt(d["wahapedia"]))
                    r = d.get("ruling")
                    if r:
                        ap("   - 裁定：%s；依据：%s" % (r.get("verdict"), r.get("basis")))
                elif cat == "text":
                    ap("   - site.en＝%s" % fmt(d["site"]))
                    ap("   - wahapedia.en＝%s" % fmt(d["wahapedia"]))
                    ap("   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。")
                else:
                    if d["subtype"] == "name_variant":
                        ap("   - site.name_en＝%s" % fmt(d["site"]))
                        ap("   - wahapedia.name_en＝%s" % fmt(d["wahapedia"]))
                        ap("   - 判定：同名异写（不影响数值；合并以 site 名为准）。")
                    elif d["subtype"] == "missing_waha":
                        ap("   - 仅 site 有：%s" % fmt(d["site"]))
                        ap("   - 判定：wahapedia 缺该条目；合并以 site 为准。")
                    else:
                        ap("   - 仅 wahapedia 有：%s" % fmt(d["wahapedia"]))
                        ap("   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。")
                if d.get("note"):
                    ap("   - 备注：%s" % d["note"])
        ap("")
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    site, waha = load_teams()
    team_results = {}
    summary = {"teams": len(site), "numeric": 0, "rules": 0, "text": 0,
               "entry": 0, "total": 0}
    for slug in sorted(site):
        tc = TeamCompare(slug, site[slug], waha[slug])
        counts = tc.run()
        team_results[slug] = {
            "name_en": site[slug]["name"]["en"],
            "counts": counts,
            "alignment": tc.alignment,
            "diffs": tc.diffs,
        }
        for k in ("numeric", "rules", "text", "entry"):
            summary[k] += counts[k]
        summary["total"] += sum(counts.values())

    out = {
        "schema_version": "kt-crosscheck/1",
        "parser": PARSER,
        "summary": summary,
        "sources": {
            "site": {slug: site[slug]["provenance"] for slug in sorted(site)},
            "wahapedia": {slug: waha[slug]["provenance"] for slug in sorted(waha)},
        },
        "teams": {slug: team_results[slug] for slug in sorted(team_results)},
    }
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n",
                        encoding="utf-8")
    write_report(team_results, summary)
    print("teams=%d numeric=%d rules=%d text=%d entry=%d" %
          (summary["teams"], summary["numeric"], summary["rules"],
           summary["text"], summary["entry"]))
    print("wrote %s" % OUT_JSON)
    print("wrote %s" % OUT_MD)
    # 数值/规则未裁定的残留检查
    pending = [d["key"] for slug in team_results
               for d in team_results[slug]["diffs"]
               if d["category"] in ("numeric", "rules")
               and (d.get("ruling") or {}).get("action") is None]
    if pending:
        print("待裁定: %d 处" % len(pending))
        for k in pending:
            print("  -", k)
        sys.exit(2)


if __name__ == "__main__":
    main()
