#!/usr/bin/env python3
"""merge_data.py — 把 killteam.cn（site）与 Wahapedia（wahapedia）两源合并为
规范数据集。

输入：  kt_data/site/teams/*.json、kt_data/wahapedia/teams/*.json（只读）
        kt_data/_crosscheck.json（crosscheck.py 的产物，含数值/规则分歧的裁定）
        kt_data/_overrides/<slug>.json（官方覆盖层，kt-override/1，只读；没有就跳过）
输出：  kt_data/teams/<slug>.json   规范数据集（schema kt-team/1，source=merged）
        kt_data/index.json          短 ID 索引（teams/operatives/weapons）
        kt_data/universal.json      通用装备（以 site 版为准，补 provenance）

合并口径（数据优先级：官方原文 > 两源一致 > site > wahapedia）：
- 数值与规则：两源一致就取 site；不一致取 _crosscheck.json 里的裁定值，并在该
  特工/武器的 notes 写“两源分歧：site＝…／wahapedia＝…／依据＝…”；无法裁定的
  （ruling.action=conflict）该值置 null 并进队顶层 conflicts 列表。
- 中文一律取 site。英文文本一致就取 site；不一致 text.en 取 site、另存
  text.en_wahapedia 并在 notes 标明。wahapedia 缺文（null）不算不一致。
- ap_cost 取非空的一侧（site 常把独特动作的 AP 费用漏成空）；两边都非空且
  不相等才记进 conflicts。
- 官方覆盖层（见 kt_data/SCHEMA.md“官方覆盖层（kt-override/1）”一节）：合并后
  应用，替换/追加官方原文；队 notes 记“官方覆盖：…”痕迹，provenance 记 overrides。
- operatives[].id＝<slug>:<小写短名>（英文名各词按字母数字分词、连字符连接、
  去掉与队名重复的前缀词）；site_id＝site 源 id（slug:序号）；ordinal 保留。
- base 等单边字段：哪边有就取哪边（两源 base 均有值且一致）。

用法：  python3 -I merge_data.py
确定性：无时间戳、遍历顺序固定；同一输入两遍运行产物逐字节相同。
配对逻辑复用 crosscheck.py（同一把尺子），保证与核对报告一致。
"""

import copy
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # import crosscheck 不落 __pycache__
# -I 模式不自动加脚本目录，显式加入以复用同目录的 crosscheck.py
sys.path.insert(0, str(Path(__file__).resolve().parent))
import crosscheck as cc  # noqa: E402  (同目录，复用 norm/pair_key/align_by_key)

BASE = Path(__file__).resolve().parent
DATA = BASE / "kt_data"
SITE_DIR = DATA / "site" / "teams"
WAHA_DIR = DATA / "wahapedia" / "teams"
OUT_TEAMS = DATA / "teams"
OUT_INDEX = DATA / "index.json"
OUT_UNI = DATA / "universal.json"
XCHECK = DATA / "_crosscheck.json"
OVERRIDES_DIR = DATA / "_overrides"

PARSER = "merge_data.py/1"

# 任务书指定的 12 个队代码
SPECIFIED_CODES = {
    "phobos-strike-team": "vsm",
    "exaction-squad": "exs",
    "void-dancer-troupe": "vdt",
    "kasrkin": "kas",
    "legion-of-the-damned": "lotd",
    "nobz-mob": "nob",
    "wyrmblade": "wyrm",
    "raveners": "rav",
    "warpcoven": "wpc",
    "nemesis-claw": "nmc",
    "goremonger": "gm",
    "angel-of-death": "aod",
}

NUMERIC_OP_FIELDS = cc.NUMERIC_OP_FIELDS
NUMERIC_WP_FIELDS = cc.NUMERIC_WP_FIELDS


# ---------------------------------------------------------------------------
# 短 ID
# ---------------------------------------------------------------------------

def op_short(team_name_en, op_name_en):
    """特工短名：英文名按字母数字分词、连字符连接；去掉与队名重复的前缀词
    （逐词比较，如 Kasrkin Sergeant → sergeant，Hearthkyn Field Medic →
    field-medic）；短名不能为空。"""
    tw = cc.tokens(team_name_en)
    ws = cc.tokens(op_name_en)
    i = 0
    while i < len(tw) and i < len(ws) and tw[i] == ws[i]:
        i += 1
    if 0 < i < len(ws):
        ws = ws[i:]
    return "-".join(ws)


def wpn_short(name_en):
    """武器短名：小写英文主名；档位括注去括号保留内容；去冠词。"""
    s = name_en.replace("(", " ").replace(")", " ")
    ts = [t for t in cc.tokens(s) if t not in ("a", "an", "the")]
    return "-".join(ts)


def uniquify(base, taken):
    """taken：已用短名集合；冲突追加 -2、-3…（按出现顺序，确定性）。"""
    if base not in taken:
        taken.add(base)
        return base
    n = 2
    while "%s-%d" % (base, n) in taken:
        n += 1
    out = "%s-%d" % (base, n)
    taken.add(out)
    return out


def initial_code(name_en):
    ts = cc.tokens(name_en)
    return "".join(t[0] for t in ts)


def assign_codes(slugs, names):
    """队代码：12 个指定之外按英文名各词首字母；冲突则按队名逐字母加长，
    加长不了再追加数字。全部唯一。"""
    codes = {}
    for slug in sorted(slugs):
        codes[slug] = SPECIFIED_CODES.get(slug) or initial_code(names[slug])
    compact = {slug: "".join(cc.tokens(names[slug])) for slug in slugs}
    next_digit = {slug: 2 for slug in slugs}
    taken_except = {}
    for _ in range(10000):
        groups = {}
        for slug in sorted(codes):
            groups.setdefault(codes[slug], []).append(slug)
        dup = [g for g in sorted(groups) if len(groups[g]) > 1]
        if not dup:
            break
        for code in dup:
            group = sorted(groups[code])
            fixed = [s for s in group if s in SPECIFIED_CODES]
            if len(fixed) == len(group):
                raise SystemExit("指定队代码冲突: %s" % group)
            for slug in group:
                if slug in SPECIFIED_CODES:
                    continue
                used = {codes[s] for s in codes if s != slug}
                c = compact[slug]
                cur = codes[slug]
                cand = None
                for L in range(len(cur) + 1, len(c) + 1):
                    if c[:L] not in used:
                        cand = c[:L]
                        break
                if cand is None:
                    cand = "%s%d" % (cur, next_digit[slug])
                    next_digit[slug] += 1
                codes[slug] = cand
    seen = {}
    for slug in sorted(codes):
        if codes[slug] in seen:
            raise SystemExit("队代码不唯一: %s=%s" % (seen[codes[slug]], slug))
        seen[codes[slug]] = slug
    return codes


# ---------------------------------------------------------------------------
# 合并工具
# ---------------------------------------------------------------------------

def js(v):
    """报告用紧凑序列化。"""
    return json.dumps(v, ensure_ascii=False)


def ruling_for(rulings, key):
    r = rulings.get(key)
    if r is None:
        return None
    if r.get("action") not in ("arbitrated", "conflict"):
        raise SystemExit("裁定缺失/未决: %s -> %r" % (key, r))
    return r


def apply_value(path, field, site_val, waha_val, ruling, notes, conflicts,
                name_en):
    """数值与规则类字段的三分支：一致取 site；有裁定取裁定；无裁定置 null 进
    conflicts。返回最终值。"""
    if site_val == waha_val:
        return site_val
    if ruling is not None and ruling["action"] == "arbitrated":
        val = ruling["value"]
        notes.append("两源分歧：site＝%s ／ wahapedia＝%s ／ 依据＝%s（裁定：%s；"
                     "采用值来自 %s）"
                     % (js(site_val), js(waha_val), ruling.get("basis"),
                        ruling.get("verdict"),
                        "site" if val == site_val else "wahapedia"))
        return val
    if ruling is not None and ruling["action"] == "conflict":
        conflicts.append({
            "path": path,
            "field": field,
            "name_en": name_en,
            "site": site_val,
            "wahapedia": waha_val,
            "reason": ruling.get("basis") or "无本地官方原文，无法裁定",
        })
        notes.append("两源分歧：site＝%s ／ wahapedia＝%s ／ 依据＝%s；无法裁定，"
                     "该值置 null，登记于队顶层 conflicts。"
                     % (js(site_val), js(waha_val), ruling.get("basis")))
        return None
    raise SystemExit("未裁定的分歧: %s.%s" % (path, field))


def merge_text(site_text, waha_text, notes, ruled_side=None):
    """双语字段：zh 取 site；en 两源一致（归一）取 site，不一致取 site 并另存
    en_wahapedia；wahapedia 缺文不算不一致。ruled_side：规则裁定后的规则文本
    直接取胜方（'site'/'wahapedia'）。返回 dict（可能带 en_wahapedia）。"""
    se = (site_text or {}).get("en")
    we = (waha_text or {}).get("en")
    out = {"en": se, "zh": (site_text or {}).get("zh")}
    if ruled_side == "wahapedia":
        out["en"] = we
        out["en_wahapedia"] = se
        notes.append("英文两源不一致（规则裁定取 wahapedia）：text.en 取 wahapedia 版，"
                     "site 版另存 en_wahapedia。")
        return out
    if ruled_side == "site":
        return out
    if cc.same_text(se, we):
        return out
    if we in (None, ""):
        return out  # wahapedia 缺文，不算分歧
    out["en_wahapedia"] = we
    notes.append("英文两源不一致：text.en 取 site 版，wahapedia 版另存 en_wahapedia"
                 "（措辞差异，不影响数值）。")
    return out


def provenance_pick(src):
    keys = ["url", "fetched", "sha256_html", "html_bytes", "parser"]
    return {k: src.get(k) for k in keys}


# ---------------------------------------------------------------------------
# 官方覆盖层（kt-override/1）—— 官方原文 > 两源一致 > site > wahapedia
# ---------------------------------------------------------------------------

def parse_path(path):
    """'operatives[2].abilities' -> ['operatives', 2, 'abilities']。"""
    keys = []
    for seg in path.split("."):
        m = re.fullmatch(r"([A-Za-z_][A-Za-z0-9_]*)((?:\[\d+\])*)", seg)
        if not m:
            raise SystemExit("覆盖路径段无法解析: %r（完整路径 %r）" % (seg, path))
        keys.append(m.group(1))
        for ix in re.findall(r"\[(\d+)\]", m.group(2)):
            keys.append(int(ix))
    return keys


def resolve_node(team, keys, path):
    node = team
    walked = []
    for k in keys:
        walked.append(k)
        if isinstance(k, int):
            if not isinstance(node, list) or k >= len(node):
                raise SystemExit("官方覆盖路径越界/非数组: %r（走到 %r）"
                                 % (path, walked))
            node = node[k]
        else:
            if not isinstance(node, dict) or k not in node:
                raise SystemExit("官方覆盖路径无法解析: %r（缺键 %r）"
                                 % (path, walked))
            node = node[k]
    return node


def check_operative_name(team, keys, path, item):
    """path 覆盖 operatives[N]… 时，用 item note 里的 name.en=XXX 核对该特工名；
    对不上就停下报错，不做猜测。"""
    m = re.search(r"name\.en=(.+?)(?:（|\(|。|；|$)", item.get("note") or "")
    if m is None or keys[0] != "operatives" or not isinstance(keys[1], int):
        return
    expected = m.group(1).strip()
    op = team["operatives"][keys[1]]
    if op["name"]["en"] != expected:
        raise SystemExit(
            "官方覆盖目标特工名不符：%s 期望 name.en=%s，实际 %s（%s）——中止，不猜测"
            % (path, expected, op["name"]["en"], op.get("id")))


def apply_overrides(team, slug):
    """应用 kt_data/_overrides/<slug>.json（存在才应用）。替换/追加，队 notes 记
    痕迹，provenance.overrides 记文件名。"""
    ofile = OVERRIDES_DIR / ("%s.json" % slug)
    if not ofile.exists():
        return
    ov = json.loads(ofile.read_text(encoding="utf-8"))
    if ov.get("schema_version") != "kt-override/1":
        raise SystemExit("%s: schema_version 不是 kt-override/1" % ofile.name)
    if ov.get("team") != slug:
        raise SystemExit("%s: team=%r 与文件名 %s 不符"
                         % (ofile.name, ov.get("team"), slug))
    for item in (ov.get("items") or []):
        path = item["path"]
        keys = parse_path(path)
        op = item.get("op")
        source = item.get("source") or "(未注明来源)"
        item_note = item.get("note") or ""
        check_operative_name(team, keys, path, item)
        if op == "append":
            arr = resolve_node(team, keys, path)
            if not isinstance(arr, list):
                raise SystemExit("官方覆盖 append 目标不是数组: %r" % path)
            entry = copy.deepcopy(item["entry"])
            arr.append(entry)
            team["notes"].append(
                "官方覆盖：%s 追加条目 %s，取自 %s；%s"
                % (path, entry.get("name", {}).get("en"), source, item_note))
        elif op is None:
            # 替换：最后一段是字段名（当前仅 *.text.en），其余为定位
            parent = resolve_node(team, keys[:-1], path)
            field = keys[-1]
            if not isinstance(parent, dict):
                raise SystemExit("官方覆盖替换目标的父节点不是对象: %r" % path)
            old = parent.get(field)
            old_w = parent.get("en_wahapedia")
            if not isinstance(item.get("official_text"), str):
                raise SystemExit("官方覆盖缺少 official_text（字符串）: %r" % path)
            parent[field] = item["official_text"]
            team["notes"].append(
                "官方覆盖：%s 取自 %s；原两源文本为 site＝%s／wahapedia＝%s；%s"
                % (path, source, json.dumps(old, ensure_ascii=False),
                   json.dumps(old_w, ensure_ascii=False)
                   if old_w is not None else "（无 en_wahapedia，两源一致或 waha 缺文）",
                   item_note))
        else:
            raise SystemExit("官方覆盖 op 不支持: %r（%s）" % (op, path))
    ov_list = team["provenance"].setdefault("overrides", [])
    if ofile.name not in ov_list:
        ov_list.append(ofile.name)


# ---------------------------------------------------------------------------
# 合并主体
# ---------------------------------------------------------------------------

class TeamMerger:
    def __init__(self, slug, site, waha, rulings, counts, alignment):
        self.slug = slug
        self.s = site
        self.w = waha
        self.rulings = rulings
        self.counts = counts
        self.alignment = alignment
        self.conflicts = []
        self.team_notes = []
        self.op_short_taken = set()
        self.index_by_pos = {}
        self.index_ops = []

    # -- 数值字段 ------------------------------------------------------------
    def op_stat(self, si, so, wo, field):
        notes = []
        val = apply_value(
            "operatives[%d].%s" % (si, field), field,
            so.get(field), (wo or {}).get(field),
            ruling_for(self.rulings,
                       "%s|op_stat|operatives[%d]|%s" % (self.slug, si, field)),
            notes, self.conflicts, so["name"]["en"])
        return val, notes

    def wpn_stat(self, si, wi, sw, ww, field):
        notes = []
        val = apply_value(
            "operatives[%d].weapons[%d].%s" % (si, wi, field), field,
            sw.get(field), (ww or {}).get(field),
            ruling_for(self.rulings, "%s|weapon_stat|operatives[%d].weapons[%d]|%s"
                       % (self.slug, si, wi, field)),
            notes, self.conflicts, sw["name"]["en"])
        return val, notes

    def wpn_rules(self, si, wi, sw, ww):
        notes = []
        key = "%s|weapon_rules|operatives[%d].weapons[%d]|rules" % (
            self.slug, si, wi)
        s_rules, w_rules = sw.get("rules"), ww.get("rules")
        if cc.set_eq(s_rules, w_rules):
            # 归一后集合一致：取 site 原样列表
            return s_rules, notes, None
        val = apply_value(
            "operatives[%d].weapons[%d].rules" % (si, wi), "rules",
            s_rules, w_rules,
            ruling_for(self.rulings, key),
            notes, self.conflicts, sw["name"]["en"])
        ruled_side = None
        r = self.rulings.get(key)
        if r is not None and r.get("action") == "arbitrated":
            if r.get("value") == ww.get("rules"):
                ruled_side = "wahapedia"
            elif r.get("value") == sw.get("rules"):
                ruled_side = "site"
        return val, notes, ruled_side

    # -- 武器 ----------------------------------------------------------------
    def merge_weapon(self, si, wi, sw, ww):
        notes = []
        w = {
            "name": {"en": sw["name"]["en"], "zh": sw["name"].get("zh")},
            "kind": sw.get("kind"),
            "attacks": None, "hit": None, "dmg_normal": None, "dmg_crit": None,
            "damage_raw": sw.get("damage_raw"),
            "range_in": None,
            "rules": None,
            "rules_text": None,
        }
        if ww is not None:
            for f in NUMERIC_WP_FIELDS:
                v, n = self.wpn_stat(si, wi, sw, ww, f)
                w[f] = v
                notes.extend(n)
            rules, n, ruled_side = self.wpn_rules(si, wi, sw, ww)
            w["rules"] = rules
            notes.extend(n)
            w["rules_text"] = merge_text(sw.get("rules_text"),
                                         ww.get("rules_text"), notes,
                                         ruled_side=ruled_side)
            if not cc.same_text(sw["name"]["en"], ww["name"]["en"]) \
                    and cc.pair_key(sw["name"]["en"]) == cc.pair_key(ww["name"]["en"]):
                notes.append("武器名两源异写：wahapedia 作 %s（不影响数值，取 site 名）。"
                             % js(ww["name"]["en"]))
        else:
            for f in NUMERIC_WP_FIELDS:
                w[f] = sw.get(f)
            w["rules"] = sw.get("rules")
            w["rules_text"] = merge_text(sw.get("rules_text"), None, notes)
            notes.append("仅 site 有此武器（wahapedia 缺），未跨源比对。")
        if notes:
            w["notes"] = notes
        return w

    # -- 能力/规则/计谋/装备 ---------------------------------------------------
    def merge_bilingual_item(self, item_s, item_w, path):
        """ability / faction_rule / ploy / equipment 条目。"""
        notes = []
        out = {
            "name": {"en": item_s["name"]["en"], "zh": item_s["name"].get("zh")},
        }
        if "kind" in item_s:
            out["kind"] = item_s.get("kind")
        if "ap_cost" in item_s:
            # ap_cost 取非空的一侧（site 常把独特动作的 AP 费用漏成空）；
            # 两边都非空且不相等才记入 conflicts，取 site 值并加注。
            sc = item_s.get("ap_cost")
            wc = (item_w or {}).get("ap_cost")
            if sc is None and wc is not None:
                out["ap_cost"] = wc
                notes.append("ap_cost 两源不一致：site 空，取 wahapedia＝%dAP。"
                             % wc)
            elif sc is not None and wc is not None and sc != wc:
                out["ap_cost"] = sc
                self.conflicts.append({
                    "path": path + ".ap_cost",
                    "field": "ap_cost",
                    "name_en": item_s["name"]["en"],
                    "site": sc,
                    "wahapedia": wc,
                    "reason": "两源 ap_cost 均非空且不相等，无法裁定，取 site 值存档",
                })
                notes.append("ap_cost 两源不一致：site＝%d ／ wahapedia＝%d；"
                             "无法裁定，取 site 值，登记于队顶层 conflicts。"
                             % (sc, wc))
            else:
                out["ap_cost"] = sc
        if "cp_cost" in item_s:
            out["cp_cost"] = item_s.get("cp_cost")
        out["text"] = merge_text(item_s.get("text"),
                                 (item_w or {}).get("text"), notes)
        if "fluff" in item_s:
            out["fluff"] = merge_text(item_s.get("fluff"),
                                      (item_w or {}).get("fluff"), notes)
        if item_w is None:
            notes.append("仅 site 有此条目（wahapedia 缺），未跨源比对。")
        elif not cc.pair_key(item_s["name"]["en"]) == cc.pair_key(item_w["name"]["en"]):
            notes.append("条目名两源异写：wahapedia 作 %s（取 site 名）。"
                         % js(item_w["name"]["en"]))
        if notes:
            out["notes"] = notes
        return out

    # -- 特工 ----------------------------------------------------------------
    def merge_operative(self, si, so, wo, short_taken):
        notes = []
        short = uniquify(op_short(self.s["name"]["en"], so["name"]["en"]),
                         short_taken)
        op = {
            "id": "%s:%s" % (self.slug, short),
            "site_id": so.get("id"),
            "ordinal": so.get("ordinal"),
            "name": {"en": so["name"]["en"], "zh": so["name"].get("zh")},
            "keywords": list(so.get("keywords") or []),
            "apl": None, "move_in": None, "save": None, "wounds": None,
            "base": None,
            "weapons": [],
            "abilities": [],
        }
        if wo is not None:
            for f in NUMERIC_OP_FIELDS:
                v, n = self.op_stat(si, so, wo, f)
                op[f] = v
                notes.extend(n)
            if not cc.pair_key(so["name"]["en"]) == cc.pair_key(wo["name"]["en"]):
                notes.append("特工名两源异写：wahapedia 作 %s（取 site 名）。"
                             % js(wo["name"]["en"]))
        else:
            for f in NUMERIC_OP_FIELDS:
                op[f] = so.get(f)
            notes.append("仅 site 有此特工（wahapedia 缺），未跨源比对。")
        # 武器
        sw_list = so.get("weapons") or []
        ww_list = (wo.get("weapons") if wo is not None else None) or []
        pairs, s_only, w_only, _ = cc.align_by_key(
            sw_list, ww_list, lambda x: x["name"]["en"])
        waha_extra = []
        for wsi, wwi, _, _ in pairs:
            op["weapons"].append(
                self.merge_weapon(si, wsi, sw_list[wsi], ww_list[wwi]))
        for wsi in s_only:
            op["weapons"].append(self.merge_weapon(si, wsi, sw_list[wsi], None))
        for wwi in w_only:
            waha_extra.append("武器 %s" % ww_list[wwi]["name"]["en"])
        # 能力
        sa_list = so.get("abilities") or []
        wa_list = (wo.get("abilities") if wo is not None else None) or []
        pairs, s_only, w_only, _ = cc.align_by_key(
            sa_list, wa_list, lambda x: x["name"]["en"])
        for asi, awi, _, _ in pairs:
            op["abilities"].append(
                self.merge_bilingual_item(sa_list[asi], wa_list[awi],
                                          "operatives[%d].abilities[%d]" % (si, asi)))
        for asi in s_only:
            op["abilities"].append(
                self.merge_bilingual_item(sa_list[asi], None,
                                          "operatives[%d].abilities[%d]" % (si, asi)))
        for awi in w_only:
            waha_extra.append("能力 %s" % wa_list[awi]["name"]["en"])
        if waha_extra:
            notes.append("wahapedia 在此特工卡多出条目（未并入）：%s。"
                         % "；".join(waha_extra))
        if notes:
            op["notes"] = notes
        self.index_by_pos[si] = {
            "id": op["id"],
            "site_id": op["site_id"],
            "short": short,
            "name_en": op["name"]["en"],
        }
        return op

    # -- 队 ------------------------------------------------------------------
    def run(self):
        s, w = self.s, self.w
        slug = self.slug
        ops_s = s.get("operatives") or []
        ops_w = w.get("operatives") or []
        pairs, s_only, w_only, shifted = cc.align_by_key(
            ops_s, ops_w, lambda x: x["name"]["en"])
        merged_ops = []
        w_only_idx = {j for _, j, _, _ in pairs}
        by_site_pos = {i: j for i, j, _, _ in pairs}
        merged_ops_by_pos = {}
        for i, j, key_eq, _ in pairs:
            merged_ops_by_pos[i] = self.merge_operative(
                i, ops_s[i], ops_w[j], self.op_short_taken)
        for i in s_only:
            merged_ops_by_pos[i] = self.merge_operative(
                i, ops_s[i], None, self.op_short_taken)
        for i in range(len(ops_s)):
            if i in merged_ops_by_pos:
                merged_ops.append(merged_ops_by_pos[i])
        self.index_ops = [self.index_by_pos[i] for i in sorted(self.index_by_pos)]
        for j in range(len(ops_w)):
            if j not in w_only_idx:
                self.team_notes.append(
                    "wahapedia 多出特工 %s（site 缺，未并入规范数据集）。"
                    % ops_w[j]["name"]["en"])
        # 阵营规则
        fr_s = s.get("faction_rules") or []
        fr_w = w.get("faction_rules") or []
        pairs, s_only, w_only, _ = cc.align_by_key(
            fr_s, fr_w, lambda x: x["name"]["en"])
        out_fr = []
        fr_by_pos = {}
        for i, j, _, _ in pairs:
            fr_by_pos[i] = self.merge_bilingual_item(fr_s[i], fr_w[j],
                                                     "faction_rules[%d]" % i)
        for i in s_only:
            fr_by_pos[i] = self.merge_bilingual_item(fr_s[i], None,
                                                     "faction_rules[%d]" % i)
        for i in range(len(fr_s)):
            out_fr.append(fr_by_pos[i])
        # 计谋
        out_ploys = {}
        for kind in ["strategy", "firefight", "strategic_asset"]:
            pl_s = (s.get("ploys") or {}).get(kind) or []
            pl_w = (w.get("ploys") or {}).get(kind) or []
            pairs, s_only, w_only, _ = cc.align_by_key(
                pl_s, pl_w, lambda x: x["name"]["en"])
            by_pos = {}
            for i, j, _, _ in pairs:
                by_pos[i] = self.merge_bilingual_item(
                    pl_s[i], pl_w[j], "ploys.%s[%d]" % (kind, i))
            for i in s_only:
                by_pos[i] = self.merge_bilingual_item(
                    pl_s[i], None, "ploys.%s[%d]" % (kind, i))
            out_ploys[kind] = [by_pos[i] for i in range(len(pl_s))]
            if pl_s and kind not in (w.get("ploys") or {}):
                self.team_notes.append(
                    "ploys.%s 仅 site 有（%d 条），wahapedia 无此类别，未跨源比对。"
                    % (kind, len(pl_s)))
        # 装备
        eq_s = (s.get("equipment") or {}).get("faction") or []
        eq_w = (w.get("equipment") or {}).get("faction") or []
        pairs, s_only, w_only, _ = cc.align_by_key(
            eq_s, eq_w, lambda x: x["name"]["en"])
        by_pos = {}
        for i, j, _, _ in pairs:
            by_pos[i] = self.merge_bilingual_item(
                eq_s[i], eq_w[j], "equipment.faction[%d]" % i)
        for i in s_only:
            by_pos[i] = self.merge_bilingual_item(
                eq_s[i], None, "equipment.faction[%d]" % i)
        out_eq = [by_pos[i] for i in range(len(eq_s))]
        # 队级 notes
        self.team_notes.insert(0,
            "两源核对（kt_data/_crosscheck_report.md）：数值 %d／规则 %d／文本 %d／"
            "条目 %d 处分歧。" % (self.counts["numeric"], self.counts["rules"],
                                 self.counts["text"], self.counts["entry"]))
        for note in self.alignment:
            self.team_notes.append("两源结构差异：%s" % note)
        team = {
            "schema_version": "kt-team/1",
            "slug": slug,
            "source": "merged",
            "provenance": {
                "parser": PARSER,
                "site": provenance_pick(s.get("provenance") or {}),
                "wahapedia": provenance_pick(w.get("provenance") or {}),
            },
            "name": dict(s.get("name") or {}),
            "faction": dict(s.get("faction") or {}),
            "grandFaction": s.get("grandFaction"),
            "season": s.get("season"),
            "classified": s.get("classified"),
            "archetypes": s.get("archetypes"),
            "operatives": merged_ops,
            "faction_rules": out_fr,
            "ploys": out_ploys,
            "equipment": {"faction": out_eq},
            "tokens": s.get("tokens") or [],
            "faq": s.get("faq") or [],
        }
        if self.conflicts:
            team["conflicts"] = self.conflicts
        team["notes"] = self.team_notes
        apply_overrides(team, slug)
        return team


def main():
    site, waha = cc.load_teams()
    xc = json.loads(XCHECK.read_text(encoding="utf-8"))
    OUT_TEAMS.mkdir(parents=True, exist_ok=True)
    codes = assign_codes(sorted(site), {k: v["name"]["en"] for k, v in site.items()})
    index_teams = {}
    index_operatives = {}
    total_bytes = 0
    for slug in sorted(site):
        tinfo = xc["teams"][slug]
        merger = TeamMerger(slug, site[slug], waha[slug],
                            {d["key"]: d.get("ruling")
                             for d in tinfo["diffs"] if d.get("ruling")},
                            tinfo["counts"], tinfo.get("alignment") or [])
        team = merger.run()
        out = OUT_TEAMS / ("%s.json" % slug)
        data = json.dumps(team, ensure_ascii=False, indent=1) + "\n"
        out.write_text(data, encoding="utf-8")
        total_bytes += len(data.encode("utf-8"))
        # 校验可读
        json.loads(out.read_text(encoding="utf-8"))
        index_teams[slug] = {
            "code": codes[slug],
            "name_en": site[slug]["name"]["en"],
            "name_zh": site[slug]["name"].get("zh"),
        }
        index_operatives[slug] = merger.index_ops
    # 武器短名从写盘后的规范文件按顺序重新唯一化，保证与文件内容一致
    index_weapons = {}
    for slug in sorted(site):
        team = json.loads((OUT_TEAMS / ("%s.json" % slug)).read_text(encoding="utf-8"))
        for op in team["operatives"]:
            taken = set()
            lst = []
            for wpn in op["weapons"]:
                short = uniquify(wpn_short(wpn["name"]["en"]), taken)
                lst.append({"short": short, "name_en": wpn["name"]["en"]})
            index_weapons[op["id"]] = lst
    index = {
        "schema_version": "kt-index/1",
        "source": "merged",
        "team_count": len(index_teams),
        "teams": {k: index_teams[k] for k in sorted(index_teams)},
        "operatives": {k: index_operatives[k] for k in sorted(index_operatives)},
        "weapons": {op_id: index_weapons[op_id]
                    for slug in sorted(site)
                    for op_id in [o["id"] for o in index_operatives[slug]]},
    }
    OUT_INDEX.write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n",
                         encoding="utf-8")
    # universal：以 site 版为准，补 provenance（已含则原样），另存
    uni = json.loads((DATA / "site" / "universal.json").read_text(encoding="utf-8"))
    if not uni.get("provenance"):
        raise SystemExit("site/universal.json 缺 provenance")
    OUT_UNI.write_text(json.dumps(uni, ensure_ascii=False, indent=1) + "\n",
                       encoding="utf-8")
    print("teams=%d index_ops=%d weapons_ops=%d conflicts=%d"
          % (len(index_teams), sum(len(v) for v in index_operatives.values()),
             len(index_weapons),
             sum(len(json.loads((OUT_TEAMS / ("%s.json" % s)).read_text(
                 encoding="utf-8")).get("conflicts", [])) for s in site)))
    print("wrote %s (teams/*.json 共 %d 字节)"
          % (OUT_TEAMS, total_bytes))
    print("wrote %s" % OUT_INDEX)
    print("wrote %s" % OUT_UNI)


if __name__ == "__main__":
    main()
