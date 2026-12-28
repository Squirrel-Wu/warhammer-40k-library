#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""kt_calc.py —— 强化自动匹配与命令行入口。

用户只给"谁、用哪把枪、打谁、战况如何"，本程序：
  1. 读 kt_data/site/teams/*.json（特工/武器面板）与 kt_buffs/*.json（强化登记表，
     跳过 _fixtures；缺文件不报错——登记表由其他人并行维护）；
  2. 按登记表 applies / when 自动找出全部适用强化（全真＝适用，有假＝不适用，
     有未知＝待确认）；
  3. 按投入档分层计算：裸面板 → 常驻（攻守 T0）→ T1~T4 逐条 → 全部可叠加；
     守方可选条目另起一组"守方＋X"；待确认条目给出"若成立"值并标注假设成立；
  4. 合成效果后调用 kt_engine.shoot_dist / volley 出精确分布；
  5. 合法性层先行：隐蔽+掩体的可选性、重型与移动、射程。

纯标准库，python3 -I 运行，兼容 Python 3.12。引擎版本 kt_engine v3。
自检：python3 -I kt_calc.py --selftest
"""
import argparse
import glob
import importlib.util
import json
import os
import re
import sys
import unicodedata
from difflib import get_close_matches
from io import StringIO

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)  # python3 -I 不挂脚本目录，手动加入

import kt_engine as eng  # noqa: E402

# ---- 数据集路径：kt_data/teams/（合并后）存在就优先读，缺的文件回落 kt_data/site/ ----
SITE_TEAMS_DIR = os.path.join(HERE, "kt_data", "site", "teams")
MERGED_TEAMS_DIR = os.path.join(HERE, "kt_data", "teams")
KT_DATA_DIR = os.path.join(HERE, "kt_data", "site")
TEAMS_DIR = MERGED_TEAMS_DIR if os.path.isdir(MERGED_TEAMS_DIR) else SITE_TEAMS_DIR
for _u in (os.path.join(MERGED_TEAMS_DIR, "universal.json"),
           os.path.join(HERE, "kt_data", "universal.json"),
           os.path.join(HERE, "kt_data", "site", "universal.json")):
    if os.path.exists(_u):
        UNIVERSAL_JSON = _u
        break
else:
    UNIVERSAL_JSON = os.path.join(HERE, "kt_data", "site", "universal.json")
KT_INDEX_JSON = os.path.join(HERE, "kt_data", "index.json")
KT_BUFFS_DIR = os.path.join(HERE, "kt_buffs")
FIXTURES_DIR = os.path.join(KT_BUFFS_DIR, "_fixtures")
OLD_ENGINE_PATH = os.path.join(BASE, "造伤计算器.py")

ENGINE_VERSION = "kt_engine v3"
TOL = 1e-12
TIERS = ["T0", "T1", "T2", "T3", "T4"]
TIERS_SET = set(TIERS)
T0 = "T0"

# ---- effect.add_rules 词表（kt_buffs/SCHEMA.md 契约） ----
RULE_BOOL = ("saturate", "severe", "rending", "punishing", "brutal",
             "relentless", "ceaseless", "balanced")
RULE_NUM = {  # name → (引擎参数, 攻方更优方向)
    "lethal": ("lethal", "min"),
    "piercing": ("pierce", "max"),
    "piercing_crits": ("pierce_crits", "max"),
    "devastating": ("dev", "max"),
    "accurate": ("accurate", "max"),
}
RULE_LIST_ONLY = ("torrent", "blast", "shock", "stun", "limited", "hot")
RULE_LIST_ONLY_ZH = {
    "torrent": "洪流（多目标溅射）",
    "blast": "爆炸（次要目标）",
    "shock": "震撼（射击序列中无效果）",
    "stun": "晕眩（APL 减益）",
    "limited": "限定（使用次数簿记）",
    "hot": "过热（自伤未卷入本表）",
}

# ---- when 谓词词表 ----
WHEN_KINDS = {
    "flag", "target_order", "target_in_cover", "target_cover_terrain",
    "target_obscured", "target_lower_by_min", "target_within",
    "range_max", "range_min", "range_gt", "range_lt",
    "target_keyword_any", "target_token",
    "target_cannot_retain_cover_save", "target_near_attacker_team",
    "target_in_attacker_territory", "friendly_within", "resource",
    "tp_min", "tp_max", "custom",
}
# 标准开关名的内置中文问句（用户直接看的必须是中文；条目自带 prompt 优先）
FLAG_PROMPTS = {
    "charged": "本次激活该特工冲锋过吗？",
    "moved": "本次激活该特工移动过吗？",
    "did_not_move": "本次激活该特工没有移动过吗？",
    "dashed": "本次激活该特工只冲刺过（未冲锋、未重新部署）吗？",
    "repositioned": "本次激活该特工执行过重新部署吗？",
    "engage_order": "目标现在处于交战命令吗？",
    "conceal_order": "目标现在处于隐蔽命令吗？",
    "on_vantage": "射手是否在制高点上？",
    "injured": "射手已重创（当前血量已降到一半以下）吗？",
    "materialised": "该特工本次激活是入场落位进场的吗？",
    "target_on_vantage": "目标是否在制高点上？",
    "target_in_smoke": "目标是否完全在烟雾区域内？",
    "attacker_in_smoke": "射手是否完全在烟雾区域内？",
    "garrisoning_bunker": "被射击的特工是否正在驻防碉堡？",
    "has_searchlight": "目标是否被探照灯照亮（带搜索灯标识）？",
    "target_cannot_retain_cover_save": "目标因某种原因不能保留掩体豁免吗？",
    "target_near_attacker_team": "目标附近有对该特工可见的攻方队友吗？",
}

STD_FLAGS = {  # --flags 标准战况开关名（SCHEMA）
    "charged", "moved", "did_not_move", "dashed", "repositioned",
    "engage_order", "conceal_order", "on_vantage", "injured", "materialised",
    "target_on_vantage", "target_in_smoke", "attacker_in_smoke",
}

EFFECT_KEYS_ATK = {
    "add_rules", "remove_rules", "reroll_one", "dmg_add", "crit_d3",
    "hit_improve", "attack_add", "ignore_obscured", "seek", "seek_light",
    "can_shoot_concealed", "promote_crit",
    "salvage_fail_on_two_fails", "deny_defence_rerolls", "ignore_injured",
}
EFFECT_KEYS_DEF = {
    "cover_save_add", "cover_save_crit", "cover_improve_choice", "def_reroll",
    "save_add", "pierce_only_on_crit", "ignore_pierce_saturate",
    "cannot_be_obscured", "dmg_reduce", "counts_as_obscured",
    "deny_attacker_rerolls", "attacker_hit_worsen", "crit_damage_as_normal",
    "ignore_pierce", "attacker_pierce_worsen",
    "ignore_saturate", "def_promote_crit", "deny_attacker_reroll_results",
    "attacker_sixes_forced_reroll",
    "attacker_attack_worsen", "dmg_cap", "def_crit_threshold",
    "def_salvage_fail_on_two_fails",
    "counts_as_in_cover", "one_crit_as_normal",
    "ignore_injured",  # 守方条目：其命中恶化与重创不叠加（16，总恶化恒 1）
}
SOURCE_TYPES = {"operative_ability", "faction_rule", "strategy_ploy",
                "firefight_ploy", "equipment", "universal", "core", "killzone"}
SIDES = ("attacker", "defender")
AFFECTS = ("shooting", "melee", "non_damage", "legality")

BANNED_ZH = ["乘隙", "干员", "回合点", "疾行", "撤离", "放倒", "伏击台",
             "无休止", "惩罚", "严重", "寻敌光", "效用雷", "爆炸雷", "杀伤雷", "转移"]


class CalcError(Exception):
    pass


# ==========================================================================
# 显示辅助（中文对齐）
# ==========================================================================

def dw(s):
    """显示宽度：东亚全角/宽字符按 2 列。"""
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in s)


def trunc(s, w):
    if dw(s) <= w:
        return s
    out = ""
    for ch in s:
        if dw(out + ch) > w - 1:
            return out + "…"
        out += ch
    return out


def pad(s, w):
    s = trunc("" if s is None else str(s), w)
    return s + " " * (w - dw(s))


def wrap_cn(text, width=100, indent="    "):
    """按显示宽度折行（中文按 2 列）：首行不缩进，续行带缩进；优先在空格处
    断行（避免英文单词被劈开）；任何信息不丢。"""
    out = []
    for para in str(text).split("\n"):
        cur = ""
        for ch in para:
            limit = width if not out else width - dw(indent)
            if dw(cur + ch) > limit:
                cut = cur.rfind(" ")
                if cut > 0 and dw(cur) > limit // 2:
                    out.append(cur[:cut])
                    cur = cur[cut + 1:] + ch
                else:
                    out.append(cur)
                    cur = ch
            else:
                cur += ch
        if cur or not para:
            out.append(cur)
    return [out[0] if out else ""] + [indent + x for x in out[1:]]


def _indented(text, indent="    "):
    """整段缩进：每行（含首行）都带 indent，宽度按含缩进计不超 100。"""
    return [indent + x for x in wrap_cn(text, width=100 - dw(indent), indent="")]


_RES_GEN = re.compile(r"^所需资源是否至少 ([0-9.]+)？$")


def merge_prompts(prompts):
    """同一资源的多个阈值问句（至少 2？至少 3？）合并成一句；
    条目自己写的 prompt 原样保留。"""
    authored, gens, out = [], [], []
    for q in prompts or []:
        m = _RES_GEN.match(q or "")
        if m:
            gens.append(float(m.group(1)))
        else:
            authored.append(q)
    if authored:
        # 条目有 prompt 就只用 prompt（不再出现通用措辞）
        return list(dict.fromkeys(authored))
    if gens:
        gs = sorted(set(gens))
        line = "所需资源是否至少 %g？" % gs[0]
        if len(gs) > 1:
            line += "（更高要求：%s）" % "、".join("%g" % g for g in gs[1:])
        out.append(line)
    return out





AFFECTS_ZH = {
    "melee": "只影响近战，不进射击数值",
    "non_damage": "不影响射击造伤（如 APL、指示物、任务收益）",
    "legality": "只影响可选目标合法性，不给数值",
}


def pct(x):
    return "%.2f%%" % (x * 100.0)


def f2(x):
    return "%.2f" % x


def pp(x):
    return "%+.2fpp" % (x * 100.0)


# ==========================================================================
# 数据装载
# ==========================================================================

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def team_path(slug):
    """合并目录优先，站点目录兜底（合并期间两处并存）。"""
    for base in (MERGED_TEAMS_DIR, SITE_TEAMS_DIR):
        p = os.path.join(base, slug + ".json")
        if os.path.exists(p):
            return p
    return os.path.join(SITE_TEAMS_DIR, slug + ".json")


def list_teams():
    names = set()
    for base in (MERGED_TEAMS_DIR, SITE_TEAMS_DIR):
        names.update(os.path.basename(p)[:-5]
                     for p in glob.glob(os.path.join(base, "*.json")))
    return sorted(names)


_OPTEAM_CACHE = {}


def load_team(slug):
    d = load_json(team_path(slug))
    d["_slug"] = slug
    return d


def team_data_date(d):
    return ((d.get("provenance") or {}).get("fetched")) or None


# ==========================================================================
# 短 ID：队缩写、特工短名、模糊匹配（不分大小写，前缀/子串，最接近 5 个）
# ==========================================================================

def team_abbr(slug):
    """队缩写 3~5 字母：多词取词首字母（legion-of-the-damned→lotd），
    单词取前 4 字母（kasrkin→kask）。只用于显示；匹配允许前缀/子串。"""
    words = [w for w in slug.split("-") if w]
    if len(words) >= 2:
        ab = "".join(w[0] for w in words)
        if 3 <= len(ab) <= 5:
            return ab
        return (ab + words[0])[:5]
    return slug[:4]


def team_code(slug):
    """显示用队代码：kt_data/index.json 的 teams[slug].code（如 goremonger→gm），
    没有 index 或没有该队时回退自动缩写（⑥）。"""
    idx = load_index()
    if idx:
        t = (idx.get("teams") or {}).get(slug)
        if isinstance(t, dict) and t.get("code"):
            return str(t["code"])
    return team_abbr(slug)


def op_words(op):
    return [w for w in re.split(r"[\s/]+", (op.get("name") or {}).get("en") or "") if w]


def op_display(op, team_slug):
    """显示短名：取本队内唯一的最短词；否则全名小写连字。"""
    words = [w.lower() for w in op_words(op)]
    try:
        team = _OPTEAM_CACHE.get(team_slug) or load_team(team_slug)
        _OPTEAM_CACHE[team_slug] = team
    except Exception:
        team = None
    if team and words:
        uniq = [w for w in words
                if sum(1 for o2 in team["operatives"]
                       if w in [x.lower() for x in op_words(o2)]) == 1]
        if uniq:
            return min(uniq, key=len)
    return "-".join(words) or (op.get("id") or "?").split(":")[-1]


def op_aliases(op):
    """特工别名：完整小写名、连字名、每个词、序号（0 基与 1 基）、id 与 site_id 尾段。
    特工 id 可能是站点格式（slug:序号）或规范格式（slug:短名），两者都认。"""
    words = [w.lower() for w in op_words(op)]
    als = set()
    if words:
        als.add(" ".join(words))
        als.add("-".join(words))
        als.update(words)
    ordn = op.get("ordinal")
    if ordn is not None:
        als.add(str(ordn))
        als.add(str(ordn + 1))
    for key in ("id", "site_id"):
        oid = op.get(key) or ""
        if ":" in oid:
            als.add(oid.split(":", 1)[1])
    return als


def _uniq(objs):
    out = []
    for o in objs:
        if all(o is not u for u in out):
            out.append(o)
    return out


_INDEX_CACHE = {}


def load_index():
    """kt_data/index.json（合并步骤产出，含 teams/operatives/weapons 短 ID）。
    存在就直接用；不存在或解析失败返回 None，由调用方从数据集自行生成。"""
    if not os.path.exists(KT_INDEX_JSON):
        return None
    if "idx" in _INDEX_CACHE:
        return _INDEX_CACHE["idx"]
    try:
        d = load_json(KT_INDEX_JSON)
        _INDEX_CACHE["idx"] = d if isinstance(d, dict) else None
    except Exception:
        _INDEX_CACHE["idx"] = None
    return _INDEX_CACHE["idx"]


def _first_key(d, keys):
    for k in keys:
        if d.get(k):
            return d[k]
    return None


class Resolver:
    def __init__(self):
        self.team_aliases = {}
        self.team_disp = {}
        self.op_extra = {}   # (slug, alias尾段) → 特工别名补充（来自 index.json）

    @classmethod
    def build(cls):
        r = cls()
        idx = load_index()
        # index.json 优先（kt-index/1：teams/operatives/weapons 短 ID）；
        # 形状兼容 dict（{"slug": {...}}）与 list（[{...}]），字段取 code/short_id/short/abbr。
        def _rows(x):
            if isinstance(x, dict):
                return list(x.items())
            if isinstance(x, list):
                return [(None, it) for it in x]
            return []

        if idx:
            for key_, t in _rows(idx.get("teams")):
                slug = key_ or (t.get("slug") if isinstance(t, dict) else None)
                short = _first_key(t, ("code", "short_id", "short", "abbr", "abbrev")) \
                    if isinstance(t, dict) else None
                if slug and short:
                    r.team_disp[slug] = str(short)
                    r.team_aliases.setdefault(slug, set()).add(str(short).lower())
            for key_, lst in _rows(idx.get("operatives")):
                for o in (lst if isinstance(lst, list) else []):
                    if not isinstance(o, dict):
                        continue
                    short = _first_key(o, ("short_id", "short", "code"))
                    if not short:
                        continue
                    oid0 = o.get("id") or o.get("site_id") or ""
                    team = key_ or (oid0.split(":")[0] if ":" in oid0 else "")
                    if not team:
                        continue
                    for key in ("id", "site_id"):
                        oid = o.get(key) or ""
                        if ":" in oid:
                            r.op_extra.setdefault(
                                (str(team).lower(), oid.split(":", 1)[1].lower()),
                                set()).add(str(short).lower())
        for slug in list_teams():
            als = {slug.lower(), slug.replace("-", "")}
            disp = r.team_disp.get(slug) or team_abbr(slug)
            r.team_disp.setdefault(slug, disp)
            als.add(disp.lower())
            for w in slug.split("-"):
                if len(w) >= 3:
                    als.add(w.lower())
            r.team_aliases[slug] = als
        return r

    def _closest(self, q, aliases):
        near = get_close_matches(q.lower(), sorted(aliases), n=5, cutoff=0.35)
        if not near:
            ql = q.lower()
            near = sorted({a for a in aliases if ql[:3] and ql[:3] in a})[:5]
        return near

    def resolve_team(self, q):
        ql = (q or "").strip().lower()
        if not ql:
            raise CalcError("队名为空")
        exact = [s for s, als in self.team_aliases.items() if ql in als]
        if len(exact) == 1:
            return exact[0]
        pref = [s for s, als in self.team_aliases.items()
                if any(a.startswith(ql) for a in als)]
        if len(pref) == 1:
            return pref[0]
        sub = [s for s in self.team_aliases if any(ql in a for a in self.team_aliases[s])]
        if len(sub) == 1:
            return sub[0]
        near = self._closest(ql, {a for als in self.team_aliases.values() for a in als})
        pretty = ["%s(%s)" % (self.team_disp.get(n, n), n) for n in near]
        raise CalcError("查不到队短 ID「%s」。最接近的 5 个：%s"
                        % (q, "、".join(pretty) or "（无）"))

    def resolve_weapon(self, op, q):
        ws = [w for w in op.get("weapons", []) if w.get("kind") == "ranged"]
        if not ws:
            raise CalcError("特工 %s 没有远程武器" % (op.get("id"),))
        ql = (q or "").strip().lower()
        if not ql:
            raise CalcError("武器名为空")
        if ql.isdigit() and 1 <= int(ql) <= len(ws):
            return ws[int(ql) - 1]

        def _norm(x):
            # 空格 / 连字符 / 下划线统一为连字符
            return re.sub(r"[\s_\-]+", "-", (x or "").lower()).strip("-")

        def _noparen(x):
            return x.replace("(", "").replace(")", "")

        qn = _norm(ql)
        qn_np = _noparen(qn)
        qwords = [t for t in qn_np.split("-") if t]
        forms = []
        for w in ws:
            f_ = _norm(w["name"]["en"])
            forms.append((f_, _noparen(f_), w))
        exact = [w for f_, np_, w in forms if f_ == qn or np_ == qn_np]
        if len(exact) == 1:
            return exact[0]
        pref = _uniq([w for f_, np_, w in forms
                      if f_.startswith(qn) or np_.startswith(qn_np)])
        if len(pref) == 1:
            return pref[0]
        sub = _uniq([w for f_, np_, w in forms
                     if qn in f_ or qn_np in np_])
        if len(sub) == 1:
            return sub[0]
        # 逐词：查询的每个词都要在武器名的某个词上有前缀/子串命中
        toks_by_w = []
        for f_, np_, w in forms:
            toks_by_w.append((w, [t for t in np_.split("-") if t]))
        wm = _uniq([w for w, toks in toks_by_w
                    if qwords and all(any(t.startswith(qw) or qw in t
                                          for t in toks) for qw in qwords)])
        if len(wm) == 1:
            return wm[0]
        # 回落：通用装备的武器（手雷等），标记 _source=universal
        uws = _uniq([w for w in universal_weapons()
                     if qn_np in _noparen(_norm(w["name"]["en"]))])
        if len(uws) == 1:
            return uws[0]
        names = ["%d=%s" % (i + 1, w["name"]["en"]) for i, w in enumerate(ws)]
        raise CalcError("查不到武器「%s」。短名可用空格、连字符或下划线分隔"
                        "（如 hot-shot_lasgun ≡ \"hot-shot lasgun\"）。"
                        "可选（序号=名称）：%s" % (q, "；".join(names)))

    def resolve_op(self, team, q):
        ops = team["operatives"]
        ql = (q or "").strip().lower()
        if not ql:
            raise CalcError("特工名为空")
        if ql.isdigit():
            n = int(ql)
            m1 = [o for o in ops if o.get("ordinal") == n - 1]   # 1 基优先
            if len(m1) == 1:
                return m1[0]
            m0 = [o for o in ops if o.get("ordinal") == n]
            if len(m0) == 1:
                return m0[0]
        pair = []
        slug = team.get("_slug", "")
        for o in ops:
            als = set(op_aliases(o))
            for key in ("id", "site_id"):
                oid = o.get(key) or ""
                if ":" in oid:
                    als |= self.op_extra.get((slug.lower(), oid.split(":", 1)[1].lower()),
                                             set())
            for a in als:
                pair.append((a, o))
        exact = _uniq([o for a, o in pair if a == ql])
        if len(exact) == 1:
            return exact[0]
        pref = _uniq([o for a, o in pair if a.startswith(ql)])
        if len(pref) == 1:
            return pref[0]
        sub = _uniq([o for a, o in pair if ql in a])
        if len(sub) == 1:
            return sub[0]
        near = self._closest(ql, {a for a, _ in pair})
        pretty = ["%s:%s" % (team.get("_slug", "?"), n) for n in near]
        raise CalcError("查不到特工短名「%s」。最接近的 5 个：%s"
                        % (q, "、".join(pretty) or "（无）"))

_UNIVERSAL_W_CACHE = []


def universal_weapons():
    """通用装备带的武器（universal.json 顶层 weapons 或 items[].weapons）。
    kind 缺失按 ranged 处理（手雷类）；标记 _source=universal 供 applies.weapon_source。"""
    global _UNIVERSAL_W_CACHE
    if _UNIVERSAL_W_CACHE:
        return _UNIVERSAL_W_CACHE
    out = []
    if not os.path.exists(UNIVERSAL_JSON):
        return out
    try:
        u = load_json(UNIVERSAL_JSON)
    except Exception:
        return out
    raw = list(u.get("weapons") or [])
    for it in u.get("items") or []:
        raw += list(it.get("weapons") or [])
    for w in raw:
        w = dict(w)
        if not w.get("kind"):
            w["kind"] = "ranged"
        w["_source"] = "universal"
        out.append(w)
    _UNIVERSAL_W_CACHE = out
    return out



class Ctx:
    """战况上下文。未提供的开关一律 None＝未知，不替用户假设。"""

    def __init__(self, a):
        self.atk_q = a.atk
        self.wpn_q = a.wpn
        self.def_q = getattr(a, "def_")
        self.order = a.order
        self.cover = a.cover
        self.obscured = a.obscured
        self.range = a.range
        self.within = a.within
        self.smoke = a.smoke
        self.vantage = a.vantage
        self.lower_by = a.lower_by
        self.tokens = _csv(a.tokens)
        self.flags, self.flags_false = _parse_flags(a.flags)
        self.res = parse_res(a.res)
        self.selected = {x.strip().lower() for x in _csv(a.selected)}
        self.tp = a.tp
        self.territory = a.territory
        self.friendlies = parse_friendlies(a.friendlies)
        self.killzone = a.killzone
        self.cp = a.cp
        self.double = bool(a.double)
        self.legacy = bool(a.legacy)
        # --chain 保持命令行顺序（不进 _csv 的 set，避免条目顺序随哈希种子漂移）
        self.chain = [x.strip() for x in a.chain.split(",") if x.strip()] \
            if a.chain else []
        self.no_def_t0 = bool(getattr(a, "no_def_t0", False))
        self.wounds_left = a.wounds_left
        self.share_limited = bool(getattr(a, "share_limited", False))
        self.all_targets = bool(getattr(a, "all_targets", False))
        self.buffs_extra = list(a.buffs_extra or [])
        self.atk_team = None
        self.def_team = None
        self.atk_op = None
        self.def_op = None
        self.weapon = None
        self.hp = None
        self.by_id = {}

    def flag(self, name):
        if name in self.flags:
            return True  # 显式 --flags 优先（派生开关也允许用 --flags 给出）
        if name in self.flags_false:
            return False  # --flags !name：显式为否（64）
        if name == "engage_order":
            return None if self.order is None else self.order == "engage"
        if name == "conceal_order":
            return None if self.order is None else self.order == "conceal"
        if name == "on_vantage":
            return self.vantage
        if name == "target_in_smoke":
            return self.smoke
        return None

    def in_cover(self):
        if self.cover is None:
            return None
        return self.cover != "none"


def _csv(s):
    if not s:
        return set()
    return {x.strip() for x in s.split(",") if x.strip()}


def _parse_flags(s):
    """--flags 名,名 → (真名集合, 显式为否名集合)。前缀 ! 表示显式为否（64）：
    自定旗标/custom 谓词可被答成"否"，"条件为否时另有读法"的条目不再停在待确认。"""
    flags, false = set(), set()
    for x in _csv(s):
        if x.startswith("!"):
            nm = x[1:].strip()
            if nm:
                false.add(nm)
        else:
            flags.add(x)
    return flags, false


def parse_res(s):
    """--res "名=值,..." → {名: 值}"""
    out = {}
    if not s:
        return out
    for part in s.split(","):
        part = part.strip()
        if not part:
            continue
        if "=" not in part:
            raise CalcError("--res 段缺等号：%r（应为 名=值）" % part)
        name, v = part.split("=", 1)
        try:
            out[name.strip()] = float(v)
        except ValueError:
            raise CalcError("--res 段值不是数字：%r" % part)
    return out


def parse_friendlies(s):
    """--friendlies "关键词:寸,..." → [(标签列表, 寸)]。一段可带多个关键词表示
    同一名友军（"ALPHA+VANGUARD:3"，41）；标签也可以是特工 id（如
    "hunter-clade:alpha:3"，配 friendly_within.operative）。"""
    out = []
    if not s:
        return out
    for part in s.split(","):
        part = part.strip()
        if not part:
            continue
        if ":" not in part:
            raise CalcError("--friendlies 段缺冒号：%r（应为 关键词:寸 或 "
                            "关键词A+关键词B:寸）" % part)
        kw, v = part.rsplit(":", 1)
        try:
            inch = float(v)
        except ValueError:
            raise CalcError("--friendlies 段无法解析：%r（应为 关键词:寸）" % part)
        labels = [x.strip() for x in kw.split("+") if x.strip()]
        if not labels:
            raise CalcError("--friendlies 段关键词为空：%r" % part)
        out.append((labels, inch))
    return out


# ==========================================================================
# when 谓词求值：'yes' / 'no' / 'unknown'
# ==========================================================================

def eval_when(preds, ctx):
    prompts, ok = [], True
    for p in preds or []:
        st = _eval_one(p.get("k"), p.get("v"), p, ctx)
        if st == "no":
            return "no", []
        if st == "unknown":
            ok = False
            prompts.append(_prompt_of(p))
    return ("yes" if ok else "unknown"), prompts


def _prompt_of(p):
    k, v = p.get("k"), p.get("v")
    if p.get("prompt"):
        return str(p["prompt"])  # 任何谓词都可以带 prompt：缺输入时用它提问
    if k == "resource":
        # 资源谓词：条目自带 prompt 优先（最上面已处理）；否则生成中文问句，
        # 绝不显示 gore_tank_level 这类内部资源名
        return "所需资源是否至少 %s？" % (p.get("min", 1))
    if k == "target_near_attacker_team":
        kws = "、".join(p.get("keywords_any") or [])
        return p.get("prompt") or (
            "目标 %s 寸内是否有对该特工可见的攻方队友%s？"
            % (v, ("（只算带关键词 %s 的）" % kws) if kws else ""))
    if k == "flag":
        nm = p.get("name") or ""
        return FLAG_PROMPTS.get(nm) or "「%s」是否成立？" % nm
    if k == "custom":
        return p.get("prompt") or "「%s」是否成立？" % (p.get("name") or k)
    if k == "target_cannot_retain_cover_save":
        return FLAG_PROMPTS.get("target_cannot_retain_cover_save")
    if k == "target_order":
        return "目标处于交战还是隐蔽命令？"
    if k == "target_in_cover":
        return "目标是否在掩体中？"
    if k == "target_cover_terrain":
        return "目标借以作掩体的地形是轻型还是重型？"
    if k == "target_obscured":
        return "目标是否被遮挡？"
    if k == "target_lower_by_min":
        return "目标比射手低多少寸？"
    if k == "target_within":
        return "目标与射手的距离是多少寸？"
    if k in ("range_max", "range_min", "range_gt", "range_lt"):
        return "射击距离是多少寸？"
    if k == "target_keyword_any":
        return "目标是否带关键词 %s？" % "、".join(v or [])
    if k == "target_token":
        return "目标身上是否有「%s」指示物？" % (p.get("name") or v)
    if k == "target_in_attacker_territory":
        return "目标是否在攻方领土内？"
    if k == "friendly_within":
        kws = "、".join(p.get("operative") or (p.get("keywords_any") or [])) or "任意"
        none_kws = "、".join(p.get("keywords_none") or [])
        tail = "；不含 %s" % none_kws if none_kws else ""
        vis = "可见友军" if p.get("visible") else "友军（按原文不要求可见）"
        return "射手 %s 寸内是否有%s（%s%s）？" % (v, vis, kws, tail)
    if k in ("tp_min", "tp_max"):
        return "当前是第几个转折点？"
    return "条件 %s 是否成立？" % k


def _eval_one(k, v, p, ctx):
    if k == "flag":
        r = ctx.flag(p.get("name") or "")
        return "unknown" if r is None else ("yes" if r else "no")
    if k == "target_order":
        if ctx.order is None:
            return "unknown"
        return "yes" if ctx.order == v else "no"
    if k == "target_in_cover":
        ic = ctx.in_cover()
        return "unknown" if ic is None else ("yes" if ic == bool(v) else "no")
    if k == "target_cover_terrain":
        return "yes" if ctx.cover == v else "unknown"
    if k == "target_obscured":
        if ctx.obscured is None:
            return "unknown"
        return "yes" if bool(ctx.obscured) == bool(v) else "no"
    if k == "target_lower_by_min":
        return "unknown" if ctx.lower_by is None else \
            ("yes" if ctx.lower_by >= float(v) else "no")
    if k == "target_within":
        return "unknown" if ctx.within is None else \
            ("yes" if ctx.within <= float(v) else "no")
    if k == "range_max":
        return "unknown" if ctx.range is None else \
            ("yes" if ctx.range <= float(v) else "no")
    if k == "range_min":
        return "unknown" if ctx.range is None else \
            ("yes" if ctx.range >= float(v) else "no")
    if k == "range_gt":  # 严格大于（增补：原文 more than）
        return "unknown" if ctx.range is None else \
            ("yes" if ctx.range > float(v) else "no")
    if k == "range_lt":  # 严格小于（原文 less than）
        return "unknown" if ctx.range is None else \
            ("yes" if ctx.range < float(v) else "no")
    if k == "target_keyword_any":
        kws = {str(x).upper() for x in (ctx.def_op or {}).get("keywords", []) or []}
        if not kws:
            return "unknown"
        return "yes" if any(str(x).upper() in kws for x in (v or [])) else "no"
    if k == "target_token":
        return "yes" if (p.get("name") or v) in ctx.tokens else "unknown"
    if k == "target_cannot_retain_cover_save":
        r = ctx.flag("target_cannot_retain_cover_save")
        return "unknown" if r is None else ("yes" if r else "no")
    if k == "target_near_attacker_team":
        r = ctx.flag("target_near_attacker_team")
        if r is None:
            return "unknown"
        return "yes" if r else "no"  # keywords_any 限定的关键词范围由用户在开关口径中保证
    if k == "target_in_attacker_territory":
        return "unknown" if ctx.territory is None else \
            ("yes" if ctx.territory else "no")
    if k == "friendly_within":
        if not ctx.friendlies:
            return "unknown"
        kws = {str(x).upper() for x in (p.get("keywords_any") or [])}
        none_kws = {str(x).upper() for x in (p.get("keywords_none") or [])}
        op_ids = {str(x).strip().lower() for x in (p.get("operative") or [])
                  if str(x).strip()}
        # 可见性按条目原文（23）：默认不要求可见，仅当条目写 "visible": true 时
        # 才是"可见友军"条款（问句随之；可见性本身由用户按 --friendlies 供的友军保证）
        for labels, inch in ctx.friendlies:
            labs = {str(x).strip().upper() for x in labels}
            lab_ids = {str(x).strip().lower() for x in labels if ":" in str(x)}
            if none_kws and (labs & none_kws):
                continue  # keywords_none：排除带这些关键词的友军
            if inch > float(v):
                continue
            matched = True
            if op_ids:
                matched = bool(lab_ids & op_ids)  # operative：特工 id 等值命中
            if matched and kws:
                matched = ("*" in labs or "ANY" in labs or "-" in labs
                           or bool(labs & kws))
            if matched:
                return "yes"
        return "no"
    if k == "resource":
        name = p.get("name") or ""
        if name in ctx.res:
            try:
                need = float(p.get("min")) if p.get("min") is not None else 1.0
            except (TypeError, ValueError):
                need = 1.0
            return "yes" if ctx.res[name] >= need else "no"
        return "unknown"
    if k == "tp_min":
        return "unknown" if ctx.tp is None else ("yes" if ctx.tp >= int(v) else "no")
    if k == "tp_max":
        return "unknown" if ctx.tp is None else ("yes" if ctx.tp <= int(v) else "no")
    if k == "custom":
        nm = p.get("name") or ""
        if nm in ctx.flags:
            return "yes"
        if nm in ctx.flags_false:  # --flags !name：显式为否（64）
            return "no"
        return "unknown"
    return "unknown"


# ==========================================================================
# applies 过滤与变体选择
# ==========================================================================

def _alias_hit(entry_ids, op, team_slug):
    """applies.operative 匹配＝等值匹配：只认特工 id、site_id、短 id 的完全相等
    （含 <队>:<短id> / <队代码>:<短id> / <队>:<site_id 尾段> 形式）。
    不做子串回退——裸队名（如 goremonger）绝不能把限定单特工的条目套到全队。"""
    if not entry_ids:
        return True
    disp = op_display(op, team_slug)
    cand = set()
    for key in ("id", "site_id"):
        v = str(op.get(key) or "").strip().lower()
        if v:
            cand.add(v)
    code = team_code(team_slug).lower()
    for p in {str(team_slug).lower(), code}:
        if disp:
            cand.add("%s:%s" % (p, disp.lower()))
        for key in ("id", "site_id"):
            oid = str(op.get(key) or "")
            if ":" in oid:
                cand.add("%s:%s" % (p, oid.split(":", 1)[1].lower()))
    if disp:
        cand.add(disp.lower())
    want = {str(x).strip().lower() for x in entry_ids if str(x).strip()}
    return bool(want & cand)


def _rule_base(s):
    """规则基名："Heavy (Reposition only)"→heavy、"Lethal 5+"→lethal、
    'Torrent 2"'→torrent、'Soulstrike *'/'Magnify *'/'Blaze*'→soulstrike/magnify/blaze
    （带星号的规则串归一，缺口册 49）。"""
    s = str(s).strip().lower().replace('"', "").replace("*", " ")
    s = re.sub(r"\([^)]*\)", "", s)
    return re.sub(r"[\d\+]+$", "", s).strip()


def applies_match(entry, op, team_slug, weapon=None):
    ap = entry.get("applies") or {}
    if not _alias_hit(ap.get("operative"), op, team_slug):
        return False
    kws_any = ap.get("keywords_any")
    if kws_any:
        kws = {str(x).upper() for x in op.get("keywords", []) or []}
        if not any(str(x).upper() in kws for x in kws_any):
            return False
    if entry.get("side") == "defender":
        return True  # 守方条目 weapon_* 无意义
    wk = ap.get("weapon_kind") or "any"
    if weapon is not None and wk not in ("any", None):
        if wk != weapon.get("kind"):
            return False
    wsrc = ap.get("weapon_source")
    if weapon is not None and wsrc in ("datacard", "universal"):
        if (weapon.get("_source") or "datacard") != wsrc:
            return False
    names = ap.get("weapon_name_any")
    if names and weapon is not None:
        wn = (weapon.get("name") or {}).get("en") or ""
        if not any(str(x).lower() in wn.lower() for x in names):
            return False
    names_none = ap.get("weapon_name_none")
    if names_none and weapon is not None:
        wn = (weapon.get("name") or {}).get("en") or ""
        if any(str(x).lower() in wn.lower() for x in names_none):
            return False
    rules = ap.get("weapon_rule_any")
    if rules and weapon is not None:
        wr = {_rule_base(r) for r in (weapon.get("rules") or [])}
        if not any(_rule_match(x, wr) for x in rules):
            return False
    return True


def _rule_match(entry_rule, wr_set):
    """weapon_rule_any 单值匹配。"x Devastating"（基名 x devastating）匹配任何
    带距离前缀的毁灭（武器基名形如 '2 devastating'）；普通 devastating 只匹配
    无距离前缀的毁灭（基名恰好是 devastating），两者互不混算。"""
    b = _rule_base(entry_rule)
    if b in wr_set:
        return True
    toks = b.split()
    if len(toks) == 2 and toks[1] == "devastating" and toks[0] in ("x", "*"):
        return any(w != "devastating" and w.endswith(" devastating")
                   and w.split()[0].isdigit() for w in wr_set)
    return False


def applies_mismatch_reasons(entry, op, slug, weapon=None):
    """--chain 严格校验用（67）：返回条目 applies 不命中的原因列表（空＝适用）。
    与 applies_match 同一套判定，只是逐项给出中文原因。"""
    ap = entry.get("applies") or {}
    out = []
    if not _alias_hit(ap.get("operative"), op, slug):
        out.append("特工不在条目 applies.operative（%s）内"
                   % (ap.get("operative") or "全队"))
    kws_any = ap.get("keywords_any")
    if kws_any:
        kws = {str(x).upper() for x in op.get("keywords", []) or []}
        if not any(str(x).upper() in kws for x in kws_any):
            out.append("特工关键词不含 %s" % "、".join(str(x) for x in kws_any))
    if entry.get("side") == "defender":
        return out  # 守方条目 weapon_* 无意义
    wk = ap.get("weapon_kind") or "any"
    if weapon is not None and wk not in ("any", None) and wk != weapon.get("kind"):
        out.append("武器类型 %s ≠ applies.weapon_kind %s" % (weapon.get("kind"), wk))
    wsrc = ap.get("weapon_source")
    if weapon is not None and wsrc in ("datacard", "universal") and \
            (weapon.get("_source") or "datacard") != wsrc:
        out.append("武器来源 ≠ applies.weapon_source %s" % wsrc)
    names = ap.get("weapon_name_any")
    if names and weapon is not None:
        wn = (weapon.get("name") or {}).get("en") or ""
        if not any(str(x).lower() in wn.lower() for x in names):
            out.append("武器名 %s 不含 %s" % (wn, "、".join(str(x) for x in names)))
    names_none = ap.get("weapon_name_none")
    if names_none and weapon is not None:
        wn = (weapon.get("name") or {}).get("en") or ""
        if any(str(x).lower() in wn.lower() for x in names_none):
            out.append("武器名 %s 含排除名 %s" % (wn, "、".join(str(x) for x in names_none)))
    rules = ap.get("weapon_rule_any")
    if rules and weapon is not None:
        wr = {_rule_base(r) for r in (weapon.get("rules") or [])}
        if not any(_rule_match(x, wr) for x in rules):
            out.append("武器规则不含 %s" % "、".join(str(x) for x in rules))
    return out


def check_effect_keys(entry):
    """效果键越词表检查 → (未知键, 只列不算键)。"""
    eff = entry.get("effect") or {}
    vocab = EFFECT_KEYS_ATK if entry.get("side") == "attacker" else EFFECT_KEYS_DEF
    bad = [k for k in eff if k not in vocab]
    listonly = []
    for it in eff.get("add_rules") or []:
        name = it if isinstance(it, str) else (it or {}).get("rule")
        if name and name.lower() in RULE_LIST_ONLY:
            listonly.append(name.lower())
    return bad, listonly


def select_effect(entry, ctx):
    """第一个全真变体取代 effect；都不真用 effect；有未知＝待确认。
    条目级 when 是所有变体的共同前提（SCHEMA）：前提未知时即使某变体全真也不得
    短路生效（缺口册 43/T 节；修法＝P9b 复核附记最小修复版，只在变体早退处加
    `and not any_unknown` 守卫，条目级未知不提前返回）。
    返回 (effect|None, status, 待确认提示)。"""
    when, prompts = eval_when(entry.get("when") or [], ctx)
    if when == "no":
        return None, "no", []
    pend = list(prompts)
    any_unknown = when == "unknown"
    for va in entry.get("variants") or []:
        vw, vp = eval_when(va.get("when") or [], ctx)
        if vw == "yes" and not any_unknown:
            return va.get("effect") or {}, "yes", []
        if vw == "unknown":
            any_unknown = True
            pend.extend(vp)
    if any_unknown:
        return None, "unknown", pend
    return entry.get("effect") or {}, "yes", []


# ==========================================================================
# 武器面板解析
# ==========================================================================

class Panel:
    def __init__(self, weapon, def_op, removed=()):
        removed_set = {_rule_base(x) for x in (removed or ())}
        rules = [r for r in (weapon.get("rules") or [])
                 if _rule_base(r) not in removed_set]
        self.heavy = any(_rule_base(r) == "heavy" for r in rules)
        # Heavy (Dash only)（68）：重型仅"冲刺以外的移动"后不可用——只冲刺过仍可射
        self.heavy_dash_only = any(
            re.search(r"heavy\s*\(\s*dash\s+only\s*\)", str(r), re.I) for r in rules)
        self.seek = any(_rule_base(r) == "seek" for r in rules)
        self.seek_light = any(_rule_base(r) in ("seek light", "seek light") for r in rules)
        self.unsupported = []
        self.unparsed = []
        kw = {}
        for r in rules:
            self._parse(r, kw)
        w = weapon
        self.A = int(w.get("attacks") or 0)
        hit = w.get("hit") or "3+"
        m = re.match(r"^(\d+)", hit)
        self.hit = int(m.group(1)) if m else 3
        self.dmg_n = int(w.get("dmg_normal") or 0)
        self.dmg_c = int(w.get("dmg_crit") or 0)
        save = def_op.get("save") or "4+"
        m = re.match(r"^(\d+)", save)
        self.save = int(m.group(1)) if m else 4
        self.range_in = w.get("range_in")
        self.kw = kw

    def _parse(self, r, kw):
        low = r.strip().lower()
        base = _rule_base(low)
        m = re.match(r'^(?:(\d+)"\s+)?devastating(?:\s+(\d+))?$', low)
        if m:
            kw["dev"] = max(kw.get("dev") or 0, int(m.group(2)) if m.group(2) else 1)
            return
        m = re.match(r"^lethal\s+(\d+)\+$", low)
        if m:
            x = int(m.group(1))
            kw["lethal"] = min(kw["lethal"], x) if kw.get("lethal") else x
            return
        m = re.match(r"^piercing crits(?:\s+(\d+))?$", low)
        if m:
            kw["pierce_crits"] = max(kw.get("pierce_crits") or 0,
                                     int(m.group(1)) if m.group(1) else 1)
            return
        m = re.match(r"^piercing(?:\s+(\d+))?$", low)
        if m:
            kw["pierce"] = max(kw.get("pierce") or 0,
                               int(m.group(1)) if m.group(1) else 1)
            return
        m = re.match(r"^accurate(?:\s+(\d+))?$", low)
        if m:
            kw["accurate"] = max(kw.get("accurate") or 0,
                                 int(m.group(1)) if m.group(1) else 1)
            return
        if base in ("saturate", "severe", "rending", "punishing", "brutal",
                    "balanced", "relentless", "ceaseless"):
            kw[base] = True
            return
        if base in ("heavy", "seek", "seek light"):
            return  # 合法性层处理
        if base in ("torrent", "blast", "shock", "stun", "limited", "hot"):
            self.unsupported.append((r.strip(), RULE_LIST_ONLY_ZH[base]))
            return
        self.unparsed.append(r.strip())

    def base_kwargs(self):
        return dict(A=self.A, hit=self.hit, dmg_n=self.dmg_n, dmg_c=self.dmg_c,
                    save=self.save, **self.kw)


def parse_panel(weapon, def_op, removed=()):
    return Panel(weapon, def_op, removed)


# ==========================================================================
# 效果合成（叠加规则由程序执行）
# ==========================================================================

def compose_attacker(effects):
    c = {"reroll_one": 0, "dmg_add_n": 0, "dmg_add_c": 0, "hit_improve": 0,
         "attack_add": 0, "ignore_obscured": False, "seek": False,
         "seek_light": False, "can_shoot_concealed": False, "removed": set(),
         "promote": False, "salvage": False, "deny_def_rerolls": False,
         "ignore_injured": False,
         "accurate_sum": 0, "accurate_n": 0,
         "lethal": None, "pierce": 0, "pierce_crits": 0, "dev": 0, "accurate": 0,
         "saturate": False, "severe": False, "rending": False, "punishing": False,
         "brutal": False, "relentless": False, "ceaseless": False, "balanced": False,
         "crit_d3": set(), "list_only": [], "bad_keys": []}
    for eff in effects:
        for k in eff:
            if k not in EFFECT_KEYS_ATK:
                c["bad_keys"].append(k)
        for it in eff.get("add_rules") or []:
            if isinstance(it, str):
                name, x = it.lower(), None
            else:
                name, x = (it.get("rule") or "").lower(), it.get("x")
            if name in RULE_BOOL:
                c[name] = True
            elif name in RULE_NUM:
                key, direction = RULE_NUM[name]
                xv = 1 if x is None else int(x)
                if key == "lethal":
                    c["lethal"] = min(c["lethal"], xv) if c["lethal"] is not None else xv
                elif key == "accurate":
                    c["accurate_sum"] += xv  # 多条精准叠加（附录：多条可按一条精准 2）
                    c["accurate_n"] += 1
                else:
                    c[key] = max(c[key], xv)
            elif name in RULE_LIST_ONLY:
                c["list_only"].append(RULE_LIST_ONLY_ZH[name])
            else:
                c["bad_keys"].append("add_rules:%s" % name)
        for r in eff.get("remove_rules") or []:
            c["removed"].add(_rule_base(r))
        if eff.get("reroll_one"):
            c["reroll_one"] += int(eff["reroll_one"])
        d = eff.get("dmg_add") or {}
        c["dmg_add_n"] += int(d.get("normal") or 0)
        c["dmg_add_c"] += int(d.get("crit") or 0)
        if eff.get("crit_d3") in ("strike", "retention"):
            c["crit_d3"].add(eff["crit_d3"])
        if eff.get("hit_improve"):
            c["hit_improve"] += int(eff["hit_improve"])
        if eff.get("attack_add"):
            c["attack_add"] += int(eff["attack_add"])
        for b in ("ignore_obscured", "seek", "seek_light", "can_shoot_concealed"):
            if eff.get(b):
                c[b] = True
        if eff.get("promote_crit"):
            c["promote"] = True
        if eff.get("salvage_fail_on_two_fails"):
            c["salvage"] = True
        if eff.get("deny_defence_rerolls"):
            c["deny_def_rerolls"] = True
        if eff.get("ignore_injured"):
            c["ignore_injured"] = True
    # 精准（65）：附录 121-122 "If a weapon has more than one instance of Accurate x,
    # you can treat it as one instance of Accurate 2 instead"——封顶只作用于多条实例；
    # 单一实例按原值（单一精准 3 不得钳成 2）。回归：单条 3→3、1+1→2、2+3→2。
    c["accurate"] = 2 if c["accurate_n"] > 1 else c["accurate_sum"]
    return c


def compose_defender(effects):
    d = {"cover_save_add": 0, "cover_save_crit": False, "cover_improve": False,
         "def_reroll": set(), "save_add": 0, "pierce_only_on_crit": False,
         "ignore_pierce_saturate": False, "cannot_be_obscured": False,
         "counts_as_obscured": False, "deny_attacker_rerolls": False,
         "attacker_hit_worsen": 0, "crit_damage_as_normal": False,
         "ignore_pierce": False, "attacker_pierce_worsen": 0,
         "ignore_saturate": False, "def_promote": False,
         "reroll_no_faces": set(), "sixes_forced_reroll": False,
         "attacker_attack_worsen": 0, "dmg_cap": None, "def_crit_threshold": None,
         "def_salvage": False, "counts_as_in_cover": None, "one_crit_as_normal": False,
         "ignore_injured": False,
         "dmg_reduce": [], "bad_keys": []}
    for eff in effects:
        for k in eff:
            if k not in EFFECT_KEYS_DEF:
                d["bad_keys"].append(k)
        d["cover_save_add"] += int(eff.get("cover_save_add") or 0)
        if eff.get("cover_save_crit"):
            d["cover_save_crit"] = True
        if eff.get("cover_improve_choice") == "crit_or_extra":
            d["cover_improve"] = True
        if eff.get("def_reroll") in ("one", "fails", "one_result"):
            d["def_reroll"].add(eff["def_reroll"])
        if eff.get("save_add"):
            d["save_add"] = max(d["save_add"], int(eff["save_add"]))
        for b in ("pierce_only_on_crit", "ignore_pierce_saturate", "cannot_be_obscured"):
            if eff.get(b):
                d[b] = True
        if eff.get("counts_as_obscured"):
            d["counts_as_obscured"] = True
        if eff.get("deny_attacker_rerolls"):
            d["deny_attacker_rerolls"] = True
        if eff.get("attacker_hit_worsen"):
            d["attacker_hit_worsen"] = max(d["attacker_hit_worsen"],
                                           int(eff["attacker_hit_worsen"]))
        if eff.get("crit_damage_as_normal"):
            d["crit_damage_as_normal"] = True
        if eff.get("ignore_pierce"):
            d["ignore_pierce"] = True
        if eff.get("attacker_pierce_worsen"):
            d["attacker_pierce_worsen"] += int(eff["attacker_pierce_worsen"])
        if eff.get("ignore_saturate"):
            d["ignore_saturate"] = True
        if eff.get("def_promote_crit"):
            d["def_promote"] = True
        for f in eff.get("deny_attacker_reroll_results") or []:
            try:
                d["reroll_no_faces"].add(int(f))
            except (TypeError, ValueError):
                pass
        if eff.get("attacker_sixes_forced_reroll"):
            d["sixes_forced_reroll"] = True
        if eff.get("attacker_attack_worsen"):
            d["attacker_attack_worsen"] += int(eff["attacker_attack_worsen"])
        if eff.get("dmg_cap") is not None:  # 0 是合法上限（"不能造伤"），不得按假值丢弃（62）
            d["dmg_cap"] = int(eff["dmg_cap"]) if d["dmg_cap"] is None \
                else min(d["dmg_cap"], int(eff["dmg_cap"]))
        if eff.get("def_crit_threshold"):
            d["def_crit_threshold"] = int(eff["def_crit_threshold"]) \
                if d["def_crit_threshold"] is None \
                else max(d["def_crit_threshold"], int(eff["def_crit_threshold"]))
        if eff.get("def_salvage_fail_on_two_fails"):
            d["def_salvage"] = True
        if eff.get("counts_as_in_cover") in ("light", "heavy"):
            # 多条同值取一致的类型；冲突时取更重的（heavy 优先，保守）
            if d["counts_as_in_cover"] is None or d["counts_as_in_cover"] == "light":
                d["counts_as_in_cover"] = eff["counts_as_in_cover"]
        if eff.get("one_crit_as_normal"):
            d["one_crit_as_normal"] = True
        if eff.get("ignore_injured"):
            d["ignore_injured"] = True  # 本条恶化与重创不叠加（16）
        for r in eff.get("dmg_reduce") or []:
            item = {"when": r.get("when") or "any",
                    "min_dmg": int(r.get("min_dmg") or 0),
                    "amount": int(r.get("amount") or 0),
                    "scope": r.get("scope") or "first"}
            if r.get("chance"):
                item["chance"] = str(r["chance"])  # 原样传给引擎
            if item not in d["dmg_reduce"]:
                d["dmg_reduce"].append(item)
    return d


def merge_attacker(kw, ac):
    """攻方合成并入引擎参数（同名武器规则不叠加：带数值取对攻方更有利的）。"""
    if ac["lethal"] is not None:
        kw["lethal"] = min(kw["lethal"], ac["lethal"]) if kw.get("lethal") else ac["lethal"]
    for k in ("pierce", "pierce_crits", "dev"):
        kw[k] = max(kw.get(k) or 0, ac[k])
    if kw.get("accurate") and ac["accurate"]:
        # 面板与条目各带精准＝多条实例：按附录可收成一条精准 2（取优不降单一高值）
        kw["accurate"] = max(kw.get("accurate") or 0, ac["accurate"], 2)
    else:
        kw["accurate"] = max(kw.get("accurate") or 0, ac["accurate"])
    for b in ("saturate", "severe", "rending", "punishing", "brutal",
              "relentless", "ceaseless", "balanced"):
        if ac[b]:
            kw[b] = True
    if ac["reroll_one"]:
        kw["reroll_one"] = kw.get("reroll_one", 0) + ac["reroll_one"]
    if ac["dmg_add_n"]:
        kw["dmg_add_n"] = kw.get("dmg_add_n", 0) + ac["dmg_add_n"]
    if ac["dmg_add_c"]:
        kw["dmg_add_c"] = kw.get("dmg_add_c", 0) + ac["dmg_add_c"]
    if ac["hit_improve"]:
        kw["hit"] = max(2, kw["hit"] - ac["hit_improve"])
    if ac["attack_add"]:
        kw["A"] = kw["A"] + ac["attack_add"]
    if ac["ignore_obscured"]:
        kw["obscured"] = False
    if ac["promote"]:
        kw["promote"] = True
    if ac["salvage"]:
        kw["close_assault"] = True  # salvage_fail_on_two_fails → 引擎 close_assault
    return kw


def _crit_as_normal_guard(kw, active):
    """crit_damage_as_normal 的守方取优守卫（59）：原文是"每颗暴伤骰可选改按普伤"，
    守方不会选更差的读法——有效暴伤 = min(暴伤, 普伤)，暴伤不高于普伤时等同没开。
    暴伤>普伤时才换（dmg_c=dmg_n、dmg_add_c=dmg_add_n）；攻方 dmg_add 二次并入后
    由 run_engine 复核。"""
    if active and (kw.get("dmg_c", 0) + kw.get("dmg_add_c", 0)) > \
            (kw.get("dmg_n", 0) + kw.get("dmg_add_n", 0)):
        kw["dmg_c"] = kw["dmg_n"]
        kw["dmg_add_c"] = kw.get("dmg_add_n", 0)
    return kw


def merge_defender(kw, dc, cover_improve=None, injured_hit=False):
    """守方合成并入引擎参数。cover_improve=(多留一颗, 留成暴成) 二选一。
    counts_as_obscured 与用户 --obscured 取或；deny_attacker_rerolls 清零攻方全部重投；
    attacker_hit_worsen 命中值加 n；crit_damage_as_normal 暴伤取普伤（守方取优）。
    injured_hit＝核心规则的"已重创命中 +1"已计入 kw（16）：守方条目带 ignore_injured
    （"与重创不叠加"）时只补差额，总恶化恒 max(恶化, 1)。"""
    if dc["counts_as_obscured"]:
        kw["obscured"] = True
    if dc["deny_attacker_rerolls"]:
        kw["balanced"] = False
        kw["relentless"] = False
        kw["ceaseless"] = False
        kw["reroll_one"] = 0
    if dc["attacker_hit_worsen"]:
        w = int(dc["attacker_hit_worsen"])
        if dc.get("ignore_injured") and injured_hit and w > 0:
            w -= 1  # 与重创不叠加：重创的 +1 已计入，只补差额（总恶化恒 1）
        if w:
            kw["hit"] = kw.get("hit", 3) + w
    if dc["crit_damage_as_normal"]:
        _crit_as_normal_guard(kw, True)
    if dc["attacker_pierce_worsen"]:
        kw["pierce"] = max(0, (kw.get("pierce") or 0) - dc["attacker_pierce_worsen"])
        kw["pierce_crits"] = max(0, (kw.get("pierce_crits") or 0)
                                 - dc["attacker_pierce_worsen"])
    if dc["ignore_pierce"]:
        kw["pierce"] = 0
        kw["pierce_crits"] = 0  # 饱和照常，不动 saturate
    if dc["cannot_be_obscured"]:
        kw["obscured"] = False
    if dc["save_add"]:
        kw["save_add"] = dc["save_add"]
    if dc["pierce_only_on_crit"]:
        kw["pierce_only_on_crit"] = True
    if dc["ignore_pierce_saturate"]:
        kw["ignore_pierce_saturate"] = True
    if dc["attacker_attack_worsen"]:
        kw["A"] = max(1, kw.get("A", 1) - dc["attacker_attack_worsen"])  # 最低 1 颗
    if dc["ignore_saturate"]:
        kw["saturate"] = False  # 攻方饱和失效（增补三）
    if dc["def_promote"]:
        kw["def_promote_crit"] = True  # 引擎同名参数（增补三）
    if dc["dmg_cap"] is not None:
        kw["dmg_cap"] = dc["dmg_cap"]  # 引擎同名参数（增补四）
    if dc["def_crit_threshold"] is not None:
        kw["def_crit_threshold"] = dc["def_crit_threshold"]  # 引擎同名参数（增补四）
    if dc["def_salvage"]:
        kw["def_salvage"] = True  # 引擎 def_salvage=True（增补四）
    if dc["reroll_no_faces"]:
        kw["no_reroll_faces"] = tuple(sorted(dc["reroll_no_faces"]))
    if dc["sixes_forced_reroll"]:
        kw["force_reroll_crits"] = True
    if dc["dmg_reduce"]:
        kw["dmg_reduce"] = tuple(dc["dmg_reduce"])
    if dc["def_reroll"]:
        kw["def_reroll"] = sorted(dc["def_reroll"], key=lambda x: x != "fails")[0]
    if dc["one_crit_as_normal"]:
        kw["crit_as_normal_once"] = True  # 引擎同名参数（增补）
    # counts_as_in_cover：不在掩体时视为借该类地形处于掩体中，得到一个掩体豁免；
    # 本来就在掩体中则无变化（不叠成两个）
    eff_cover = bool(kw.get("in_cover")) or dc["counts_as_in_cover"] is not None
    if dc["counts_as_in_cover"] is not None and not kw.get("in_cover"):
        # 引擎不认识 counts_as_in_cover：不在掩体时按"借该类地形处于掩体中"给 1 个
        # 掩体豁免（本来在掩体则无变化，不叠加；饱和剥光仍由引擎处理）
        kw["cover_saves"] = 1
    # （合法性层的有效掩体地形由 legality_check 从 dc 取，不进引擎参数）
    base_cs = kw.get("cover_saves")
    if base_cs is None:
        base_cs = 1 if eff_cover else 0
    saturated = bool(kw.get("saturate")) and not kw.get("ignore_pierce_saturate")
    can_retain = eff_cover and not saturated  # 掩体改善只在本来能保留至少一个豁免时生效
    if cover_improve is not None:
        if can_retain:
            extra, ccrit = cover_improve
            kw["cover_saves"] = base_cs + (1 if extra else 0) + dc["cover_save_add"]
            if ccrit:
                kw["cover_save_crit"] = True
    else:
        if can_retain:
            if dc["cover_save_add"]:
                kw["cover_saves"] = base_cs + dc["cover_save_add"]
            if dc["cover_save_crit"]:
                kw["cover_save_crit"] = True
    return kw


def expand_kwargs(panel_base, scen, ac, dc, injured_hit=False):
    """合成候选引擎参数列表 [(kwargs, 说明)]。
    攻方致命一击读法冲突、守方重投冲突、掩体豁免二选一 → 多候选，由调用方择优。"""
    kw = dict(panel_base)
    kw.update(scen)
    merge_attacker(kw, ac)
    crits = sorted(ac["crit_d3"]) or [None]
    rerolls = sorted(dc["def_reroll"], key=lambda x: x != "fails") or [None]
    improves = [(None, None)] if not dc["cover_improve"] else \
        [(False, True), (True, False)]
    variants = []
    for cd in crits:
        k2 = dict(kw)
        if cd:
            k2["crit_d3"] = cd
        for dr in rerolls:
            for extra, ccrit in improves:
                k3 = dict(k2)
                if dc["cover_improve"]:
                    k3 = merge_defender(k3, dc, cover_improve=(extra, ccrit),
                                        injured_hit=injured_hit)
                else:
                    k3 = merge_defender(k3, dc, injured_hit=injured_hit)
                if dr:
                    k3["def_reroll"] = dr
                if ac.get("deny_def_rerolls"):
                    k3.pop("def_reroll", None)  # deny_defence_rerolls → 守方重投置空
                note = []
                if cd:
                    note.append("致命一击按%s读法" %
                                ("结算加 D3" if cd == "strike" else "保留即加 D3"))
                if dr:
                    note.append("守方重投%s失败防御骰" %
                                ("全部" if dr == "fails"
                                 else "一颗（按点数二选一）" if dr == "one_result" else "一颗"))
                if dc["cover_improve"]:
                    note.append("守方掩体豁免二选一：%s" %
                                ("留成暴成" if ccrit else "多留一颗"))
                variants.append((k3, "；".join(note)))
    return variants


def pick_variant(results, direction="defender"):
    """[(kill, edmg, kwargs, note[, raw])] → 择优。
    direction="defender"（默认）：杀率低者，再比期望伤低者；同一结果下攻方取期望伤高者。
    direction="attacker"：杀率高者，再比期望伤高者（duration=action 攻方放置择优）。"""
    if len(results) == 1:
        r = results[0]
        if len(r) == 5:
            k, e, kw, n, raw = r
            return k, e, kw, n, raw, ""
        k, e, kw, n = r
        return k, e, kw, n, None, ""
    if direction == "attacker":
        best = max(results, key=lambda r: (round(r[0], 12), round(r[1], 12)))
        grp = [r for r in results if abs(r[0] - best[0]) < 1e-12]
        winner = max(grp, key=lambda r: r[1])
        tag = "（已按攻方择优）"
    else:
        best = min(results, key=lambda r: (round(r[0], 12), round(r[1], 12)))
        grp = [r for r in results if abs(r[0] - best[0]) < 1e-12]
        winner = min(grp, key=lambda r: r[1])
        tag = "（已按守方择优）"
    notes = sorted({r[3] for r in results if r[3]})
    raw = winner[4] if len(winner) == 5 else None
    return winner[0], winner[1], winner[2], winner[3], raw, \
        ("；".join(notes) + tag) if notes else tag


# ==========================================================================
# 合法性层
# ==========================================================================

def row_heavy(panel, ac):
    return panel.heavy and "heavy" not in ac["removed"]


def legality_check(panel, ac, ctx, dc=None, leg=None):
    """→ (可选性 'ok'|'blocked'|'unknown', 原因, 怎样才能打到)。
    remove_rules 含 range 时忽略武器射程；含 heavy 时忽略重型限制。
    counts_as_in_cover：目标视为借该类地形处于掩体中（被索敌（轻型）/索敌/制高点反制）。
    leg＝登记的守方 affects=legality 条款（39，程序按 when 形状归类消费）：
      "deny"＝不可被选为目标类（when 含 target_in_cover/target_order=conceal）——
        优先于索敌/制高点等一切豁免，唯 2 寸内例外；
      "light_cover"＝不能借轻型地形作掩体类（when 含 target_cover_terrain=light）——
        轻型掩体不算掩体（可选性层），掩体豁免照留；
      "deny_unknown"/"light_cover_unknown"＝条件未知 [(名, 问句)]，把 ok 降为待确认。
    无结构化条款的重定向/灵能光环类条目仍只列不算。"""
    if (ctx.range is not None and panel.range_in is not None
            and ctx.range > panel.range_in and "range" not in ac["removed"]):
        return ("blocked", "超出武器射程（射程 %s 寸，给了 %g 寸）" % (panel.range_in, ctx.range),
                "贴近到射程内")
    if row_heavy(panel, ac) and ctx.flag("moved") is True:
        if not panel.heavy_dash_only:
            return ("blocked", "本次激活移动过，不能用这把武器（重型）",
                    "本激活不移动再射击，或用去掉重型的强化")
        if ctx.flag("dashed") is True:
            pass  # Heavy (Dash only)：只冲刺过的移动仍可射（68）
        elif ctx.flag("dashed") is None:
            return ("unknown",
                    "武器为重型（仅冲刺）：本激活移动过；若该移动只是冲刺则仍可用",
                    "确认本次激活是否只冲刺过（--flags dashed；冲锋/重新部署/撤退"
                    "等冲刺以外的移动则不可用）")
        else:
            return ("blocked",
                    "本次激活执行过冲刺以外的移动，不能用这把武器（重型仅冲刺）",
                    "本激活只冲刺（或不移动）再射击，或用去掉重型的强化")
    conceal = ctx.flag("conceal_order")
    ic = ctx.in_cover()
    caic = (dc or {}).get("counts_as_in_cover") if dc else None
    eff_cover = bool(ic) or caic is not None
    eff_terrain = ctx.cover if ic else caic
    lc = leg or {}
    leg_note = ""
    # （一）"不能借轻型地形作掩体"类（39，如 粗野/武器哨卫/噩梦巨物）：
    # 轻型掩体不再算掩体（可选性层）→ 可选；引擎层掩体豁免照留（不剥）
    if conceal is True and eff_cover and lc.get("light_cover") \
            and eff_terrain == "light":
        eff_cover = False
        eff_terrain = None
        leg_note = "因〈%s〉可选：其原文为不能借轻型地形作掩体（掩体豁免照留）" \
            % "、".join(lc["light_cover"])
    # （二）"不可被选为目标"类（39，如 SHIFTY/隐蔽协议/暗影铭文）：条款 when 已含
    # 隐蔽/掩体前提（进入本桶即成立），优先于索敌/制高点等一切豁免，唯 2 寸内例外
    if lc.get("deny") and not (ctx.within is not None and ctx.within <= 2):
        return ("blocked",
                "因〈%s〉不可选：隐蔽命令且在掩体中＝不可选（优先于索敌/制高点等，"
                "唯 2 寸内例外）" % "、".join(lc["deny"]),
                "贴近至其 2 寸内；或让其转交战命令/离开掩体")
    seek_any = bool(ac["seek"]) or panel.seek
    seek_light_any = bool(ac["seek_light"]) or panel.seek_light
    if conceal is True and eff_cover:
        if not (ac["can_shoot_concealed"] or seek_any
                or (seek_light_any and eff_terrain == "light")
                or (ctx.vantage is True and ctx.lower_by is not None
                    and ctx.lower_by >= 2 and eff_terrain == "light")
                or (ctx.within is not None and ctx.within <= 2)):
            how = ("让目标转交战命令或离开掩体；或武器/条目获得索敌（任意地形）或"
                   "索敌（轻型）（仅轻型地形）；或攻方在制高点且目标低 2 寸以上"
                   "（仅轻型地形）；或贴近至 2 寸内")
            return "blocked", "目标是隐蔽命令且视为在掩体中＝不可选", how
        return _leg_unknown_downgrade(lc, "ok", leg_note)
    if conceal is None or eff_cover is None:
        return ("unknown",
                "目标命令或掩体情况未知；若目标为隐蔽命令且在掩体中则不可选",
                "确认 --order 与 --cover；例外：索敌／索敌（轻型）（仅轻型）、"
                "制高点低 2 寸以上（仅轻型）、2 寸内、去隐蔽类强化")
    return _leg_unknown_downgrade(lc, "ok", leg_note)


def _leg_unknown_downgrade(lc, status, why):
    """登记合法性条款条件未知时把"可选"降为待确认（39：未知→待确认）；
    已不可选的结果不受影响（未知条款不会比已判不可选更严）。"""
    unk = list(lc.get("deny_unknown") or []) + list(lc.get("light_cover_unknown") or [])
    if not unk or status != "ok":
        return status, why, ""
    names = "、".join(nm for nm, _q in unk)
    qs = "；".join(q for _nm, q in unk if q)
    return ("unknown",
            "合法性条款〈%s〉条件未知：若成立则改变可选性（deny 类→不可选，"
            "不借轻型掩体类→可选）%s" % (names, ("；问：" + qs) if qs else ""),
            qs)


# ==========================================================================
# 登记表装载与候选收集
# ==========================================================================

def load_buffs(killzone=None, extra=(), include_fixtures=False,
               atk_slug=None, def_slug=None, fixtures_only=False):
    """读登记表。候选＝攻方队 ∪ 守方队 ∪ universal ∪ core ∪ 当前杀伤区。
    缺文件不报错（登记表由其他人并行维护）。_fixtures 不参与正式计算；
    fixtures_only=True 时只读夹具（自检用，不受他人并行写正式表影响）。"""
    paths = []
    if not fixtures_only:
        want = set()
        for s in (atk_slug, def_slug):
            if s:
                want.add(s.lower())
        want |= {"universal", "core"}
        for p in sorted(glob.glob(os.path.join(KT_BUFFS_DIR, "*.json"))):
            try:
                d = load_json(p)
            except Exception:
                paths.append(p)
                continue
            scope = (d.get("team") or d.get("scope") or "").lower()
            if scope in want:
                paths.append(p)
        if killzone:
            p = os.path.join(KT_BUFFS_DIR, "killzone_%s.json" % killzone)
            if os.path.exists(p):
                paths.append(p)
    fixture_glob = sorted(glob.glob(os.path.join(FIXTURES_DIR, "*.json"))) \
        if include_fixtures else []
    for e in extra or ():
        paths.append(e)
    paths += fixture_glob
    explicit = {os.path.abspath(p) for p in fixture_glob} | \
        {os.path.abspath(p) for p in (extra or ())}
    seen, files = set(), []
    for p in paths:
        rp = os.path.abspath(p)
        if rp in seen:
            continue
        seen.add(rp)
        try:
            d = load_json(p)
        except Exception as ex:
            files.append({"_path": p, "_error": str(ex), "entries": []})
            continue
        d["_path"] = p
        # 显式加载（--buffs-extra / 夹具）豁免 side 与来源队一致性检查
        d["_explicit"] = rp in explicit
        files.append(d)
    return files


def iter_entries(files):
    for f in files:
        for e in f.get("entries") or []:
            yield f, e


def entry_label(e):
    """显示名：有中文名（name_zh）就显示中文，没有才显示英文（①）。"""
    src = e.get("source") or {}
    return src.get("name_zh") or src.get("name_en") or e.get("id") or "?"


def entry_label_en(e):
    return (e.get("source") or {}).get("name_en") or e.get("id") or "?"


def entry_cost(e):
    c = e.get("cost") or {}
    bits = []
    if c.get("cp"):
        bits.append("CP%d" % c["cp"])
    if c.get("ap"):
        bits.append("%dAP" % c["ap"])
    if c.get("limit") and c["limit"] != "不限":
        bits.append(str(c["limit"]))
    return "·".join(bits) or "—"


def setup_note(e, by_id):
    s = e.get("setup")
    if not s:
        return ""
    ids = s if isinstance(s, list) else [s]
    outs = []
    for i in ids:
        pre = by_id.get(i)
        if pre is not None:
            outs.append("需先：%s（%s）" % (entry_label(pre), entry_cost(pre)))
        else:
            outs.append("需先：%s（登记表未见该前置）" % i)
    return "；".join(outs)


def eff_effect(e, ctx):
    eff, _st, _p = select_effect(e, ctx)
    return eff or {}


def gather(files, ctx):
    """applies 过滤 → when 求值 → 分桶。
    守方 affects=legality 条目按 when 形状归类（39）：when 含
    target_cover_terrain=light → "不能借轻型地形作掩体"（可选类）；
    含 target_in_cover/target_order=conceal → "不可被选为目标"类；
    其余（重定向/灵能光环等）仍只列不算。when 求值：全真→消费，
    有未知→进 unknown 桶（可选性降为待确认），全假→丢弃。"""
    atk, dfn, atk_pend, def_pend, uncomputed = [], [], [], [], []
    leg = {"deny": [], "light_cover": [], "deny_unknown": [], "light_cover_unknown": []}
    by_id = {}
    for _f, e in iter_entries(files):
        if e.get("id"):
            by_id[e["id"]] = e
    for f, e in iter_entries(files):
        side = e.get("side")
        if side not in SIDES:
            continue
        # 队伍文件里 side 与本队相反的条目不进候选（咒缚军团的"被射击时"条款
        # 不能套在别的守方头上）；scope 文件与显式加载（夹具）不受限
        fteam = str(f.get("team") or "").lower()
        if not f.get("_explicit") and fteam and not f.get("_error"):
            if side == "attacker" and fteam != str(ctx.atk_team[0]).lower():
                continue
            if side == "defender" and fteam != str(ctx.def_team[0]).lower():
                continue
        if side == "attacker":
            op, slug = ctx.atk_op, ctx.atk_team[0]
        else:
            op, slug = ctx.def_op, ctx.def_team[0]
        if op is None:
            continue
        if not applies_match(e, op, slug, ctx.weapon if side == "attacker" else None):
            continue
        # 依赖战前选派的条目：未用 --selected 点名 → 不自动进常驻/全部可叠加，
        # 进待确认组逐条问 prompt 并给"若已选派"数值（增补：choice 字段）
        ch = e.get("choice")
        if isinstance(ch, dict) and ch.get("name") and \
                ch["name"].strip().lower() not in ctx.selected:
            continue  # 由 choice_pending 阶段统一处理
        if e.get("affects") == "legality" and side == "defender" and e.get("when"):
            preds = e.get("when") or []
            is_light_cover = any(pp.get("k") == "target_cover_terrain"
                                 and pp.get("v") == "light" for pp in preds)
            is_deny = any(pp.get("k") == "target_in_cover"
                          or (pp.get("k") == "target_order" and pp.get("v") == "conceal")
                          for pp in preds)
            if is_light_cover or is_deny:
                st_l, prompts_l = eval_when(preds, ctx)
                if st_l == "no":
                    continue
                fam = "light_cover" if is_light_cover else "deny"
                if st_l == "yes":
                    leg[fam].append(e)  # 已被合法性层消费，不再进"适用但未算"
                else:
                    leg[fam + "_unknown"].append((e, prompts_l))
                continue
        if e.get("affects") != "shooting":
            st, prompts = eval_when(e.get("when") or [], ctx)
            if st == "no":
                continue
            tag = "" if st == "yes" else "（条件待确认）"
            uncomputed.append((e, tag, prompts))
            continue
        bad, _lo = check_effect_keys(e)
        if bad:
            uncomputed.append((e, "（效果键越词表：%s，只列不算）" % "、".join(bad), []))
            continue
        if not e.get("effect") and \
                not any(va.get("effect") for va in (e.get("variants") or [])
                        if isinstance(va, dict)):
            # affects=shooting 但 effect 与变体全空：纯前置动作/标记类条目，
            # 不进数值表（⑦）
            uncomputed.append((e, "（无数值效果：前置动作/标记类，只列不算）", []))
            continue
        _effx, st, prompts = select_effect(e, ctx)
        if st == "no":
            continue
        if st == "yes":
            (atk if side == "attacker" else dfn).append(e)
        else:
            (atk_pend if side == "attacker" else def_pend).append((e, prompts))

    def key(it):
        e = it[0] if isinstance(it, tuple) else it
        return (TIERS.index(e["tier"]) if e.get("tier") in TIERS_SET else 9,
                e.get("id") or "")
    # 未点名的 choice 条目：逐条进待确认（若已选派数值），走 select_effect 判定
    choice_pend = []
    for f, e in iter_entries(files):
        ch = e.get("choice")
        if not (isinstance(ch, dict) and ch.get("name")) or \
                ch["name"].strip().lower() in ctx.selected:
            continue
        side = e.get("side")
        if side not in SIDES:
            continue
        fteam = str(f.get("team") or "").lower()
        if not f.get("_explicit") and fteam and not f.get("_error"):
            if side == "attacker" and fteam != str(ctx.atk_team[0]).lower():
                continue
            if side == "defender" and fteam != str(ctx.def_team[0]).lower():
                continue
        op = ctx.atk_op if side == "attacker" else ctx.def_op
        slug = ctx.atk_team[0] if side == "attacker" else ctx.def_team[0]
        if op is None:
            continue
        if not applies_match(e, op, slug, ctx.weapon if side == "attacker" else None):
            continue
        if e.get("affects") != "shooting":
            uncomputed.append((e, "（依赖战前选派，未点名）", []))
            continue
        bad, _lo = check_effect_keys(e)
        if bad:
            continue  # 已在越词表桶里
        prompt = ch.get("prompt") or ("是否选派「%s」（%s）？" % (ch["name"], ch.get("group") or "战前选择"))
        _effx2, st, vprompts = select_effect(e, ctx)
        if st == "no":
            continue
        pend_e = {"entry": e, "prompt": prompt, "side": side,
                  "vprompts": vprompts}
        choice_pend.append(pend_e)
    key_c = lambda it: (TIERS.index(it["entry"]["tier"]) if it["entry"].get("tier") in TIERS_SET else 9,
                        it["entry"].get("id") or "")
    choice_pend.sort(key=key_c)
    atk.sort(key=key)
    dfn.sort(key=key)
    atk_pend.sort(key=key)
    def_pend.sort(key=key)
    return {"atk": atk, "def": dfn, "atk_pend": atk_pend, "def_pend": def_pend,
            "choice_pend": choice_pend,
            "leg_deny": leg["deny"], "leg_light_cover": leg["light_cover"],
            "leg_deny_unknown": leg["deny_unknown"],
            "leg_light_cover_unknown": leg["light_cover_unknown"],
            "uncomputed": uncomputed, "by_id": by_id}


def cost_ok(e, ctx):
    cp = (e.get("cost") or {}).get("cp") or 0
    return ctx.cp is None or cp <= ctx.cp


def _weapon_applies_ok(wa, ctx):
    """weapon_applies（只用武器相关键）是否被所选武器满足。"""
    if not isinstance(wa, dict) or not wa:
        return True
    pseudo = {"side": "attacker", "applies": wa}
    return applies_match(pseudo, ctx.atk_op, ctx.atk_team[0], ctx.weapon)


def shoot_count_for(ctx, files):
    """该特工登记的射击次数 → (n, note, 待确认问句, 待确认, weapon_applies 未满足原因)。
    小队文件顶层 shoot_count_overrides 按顺序取第一条 applies 命中的，优先于
    shoot_count；每一项可带 when 与 weapon_applies：weapon_applies 不满足→按 1 次
    并注明原因；when 全真才生效，有未知输入进待确认（按单射算并标明）。都没有＝1。"""
    n, note = 1, None
    for f in files:
        if f.get("_error") or not f.get("team") or not ctx.atk_team:
            continue
        if str(f["team"]).lower() != str(ctx.atk_team[0]).lower():
            continue
        for ov in f.get("shoot_count_overrides") or []:
            pseudo = {"side": "attacker", "applies": ov.get("applies")}
            if not applies_match(pseudo, ctx.atk_op, ctx.atk_team[0], ctx.weapon):
                continue
            wa = ov.get("weapon_applies")
            if not _weapon_applies_ok(wa, ctx):
                return (1, ov.get("note") or None, None, False,
                        "所选武器 %s 不满足该条款的 weapon_applies，按 1 次"
                        % ((ctx.weapon.get("name") or {}).get("en") or "?"))
            when = ov.get("when") or []
            if when:
                st, prompts = eval_when(when, ctx)
                if st == "no":
                    continue
                if st == "unknown":
                    return 1, ov.get("note") or None, \
                        (_prompt_of(when[0]) if prompts else None), True, None
            return int(ov.get("n") or 1), ov.get("note") or None, None, False, None
        sc = f.get("shoot_count")
        if isinstance(sc, dict) and sc.get("n"):
            wa = sc.get("weapon_applies")
            if wa is not None and not _weapon_applies_ok(wa, ctx):
                return (1, sc.get("note") or None, None, False,
                        "所选武器 %s 不满足 shoot_count 的 weapon_applies，按 1 次"
                        % ((ctx.weapon.get("name") or {}).get("en") or "?"))
            when = sc.get("when") or []
            if when:  # shoot_count 也可带 when，逻辑与 overrides 相同
                st_, prompts_ = eval_when(when, ctx)
                if st_ == "no":
                    return 1, sc.get("note") or None, None, False, None
                if st_ == "unknown":
                    return 1, sc.get("note") or None, \
                        (prompts_[0] if prompts_ else _prompt_of(when[0])), True, None
            return int(sc["n"]), sc.get("note") or None, None, False, None
        break  # 只看攻方队文件
    return n, note, None, False, None


# ==========================================================================
# 行计算
# ==========================================================================

def scenario_kwargs(ctx, assume_cover=None, assume_obscured=None, assume_smoke=None):
    ic = ctx.in_cover() if assume_cover is None else assume_cover
    ob = ctx.obscured if assume_obscured is None else assume_obscured
    sm = ctx.smoke if assume_smoke is None else assume_smoke
    return {"in_cover": bool(ic), "obscured": bool(ob), "smoke": bool(sm)}


def unknown_scen_facts(ctx):
    out = []
    if ctx.cover is None:
        out.append(("目标是否在掩体中？（--cover none|light|heavy）", "cover"))
    if ctx.obscured is None:
        out.append(("目标是否被遮挡？（--obscured）", "obscured"))
    if ctx.smoke is None:
        out.append(("目标是否完全在烟雾区域内？（--smoke）", "smoke"))
    if ctx.order is None:
        out.append(("目标处于交战还是隐蔽命令？（--order engage|conceal）", "order"))
    return out


# ---- 引擎能力探测：另一 agent 在同步增补引擎参数，未就绪时降级并注明 ----
_FEAT_CACHE = {}
_FEAT_NAME = {
    "no_reroll_faces": ("no_reroll_faces", (1,)),
    "force_reroll_crits": ("force_reroll_crits", True),
    "def_promote_crit": ("def_promote_crit", True),
    "def_reroll_one_result": ("def_reroll", "one_result"),
    "dmg_reduce_chance": ("dmg_reduce",
                          ({"when": "any", "min_dmg": 1, "amount": 1,
                            "scope": "first", "chance": "5+"},)),
    "dmg_cap": ("dmg_cap", 3),
    "def_crit_threshold": ("def_crit_threshold", 5),
    "def_salvage": ("def_salvage", True),
    "crit_as_normal_once": ("crit_as_normal_once", True),
}
_FEAT_ZH = {
    "no_reroll_faces": "指定点数禁攻方重投",
    "force_reroll_crits": "攻方 6 强制重投",
    "def_promote_crit": "守方普成转暴成",
    "def_reroll_one_result": "守方按点数二选一重投",
    "dmg_reduce_chance": "带概率的减伤",
    "dmg_cap": "伤害封顶",
    "def_crit_threshold": "守方暴成门槛",
    "def_salvage": "守方失败骰救回",
    "crit_as_normal_once": "首暴按普伤",
}


def engine_supports(feature):
    """探测 kt_engine 是否支持某增补参数；结果缓存。"""
    if feature in _FEAT_CACHE:
        return _FEAT_CACHE[feature]
    key, val = _FEAT_NAME[feature]
    try:
        eng.shoot_dist(A=1, hit=3, dmg_n=1, dmg_c=1, save=3, **{key: val})
        ok_ = True
    except (TypeError, ValueError):
        ok_ = False
    _FEAT_CACHE[feature] = ok_
    return ok_


def _engine_filter(kw):
    """引擎尚未支持的增补参数先剥掉，返回 (kw, 剥掉的中文说明列表)。"""
    dropped = []
    if "no_reroll_faces" in kw and not engine_supports("no_reroll_faces"):
        kw.pop("no_reroll_faces")
        dropped.append(_FEAT_ZH["no_reroll_faces"])
    if "force_reroll_crits" in kw and not engine_supports("force_reroll_crits"):
        kw.pop("force_reroll_crits")
        dropped.append(_FEAT_ZH["force_reroll_crits"])
    if "def_promote_crit" in kw and not engine_supports("def_promote_crit"):
        kw.pop("def_promote_crit")
        dropped.append(_FEAT_ZH["def_promote_crit"])
    if "dmg_cap" in kw and not engine_supports("dmg_cap"):
        kw.pop("dmg_cap")
        dropped.append(_FEAT_ZH["dmg_cap"])
    if "def_crit_threshold" in kw and not engine_supports("def_crit_threshold"):
        kw.pop("def_crit_threshold")
        dropped.append(_FEAT_ZH["def_crit_threshold"])
    if "def_salvage" in kw and not engine_supports("def_salvage"):
        kw.pop("def_salvage")
        dropped.append(_FEAT_ZH["def_salvage"])
    if "crit_as_normal_once" in kw and not engine_supports("crit_as_normal_once"):
        kw.pop("crit_as_normal_once")
        dropped.append(_FEAT_ZH["crit_as_normal_once"])
    if kw.get("def_reroll") == "one_result" and not engine_supports("def_reroll_one_result"):
        kw.pop("def_reroll")
        dropped.append(_FEAT_ZH["def_reroll_one_result"])
    if kw.get("dmg_reduce"):
        red = []
        changed = False
        for r in kw["dmg_reduce"]:
            if "chance" in r and not engine_supports("dmg_reduce_chance"):
                r = {k: v for k, v in r.items() if k != "chance"}
                changed = True
            red.append(r)
        if changed:
            kw["dmg_reduce"] = tuple(red)
            dropped.append(_FEAT_ZH["dmg_reduce_chance"])
    return kw, dropped


def apply_injured(kw, ctx, ac):
    """核心规则：射手已重创时命中值恶化 1；攻方有 ignore_injured 时不恶化（增补四）。"""
    if ctx is not None and ctx.flag("injured") is True \
            and not ac.get("ignore_injured"):
        kw["hit"] = kw.get("hit", 3) + 1
    return kw


def entry_duration(e, share_limited=False):
    """条目生效时长 → "one"（双射只作用于一发）或 "both"（两发都算）。
    填了 duration：activation/turning_point/battle → both；兼容旧值 action → one。
    没填：由 cost.limit 判断——限次的（每转折点一次、每场一次、每激活一次等）→ one；
    不限次的 → both。share_limited=True（--share-limited，旧手册读法）时把"没填且限次"
    的条目当作两发同享；显式填的 duration 不受影响。"""
    d = e.get("duration")
    if d in ("activation", "turning_point", "battle"):
        return "both"
    if d == "action":
        return "one"
    if (e.get("source") or {}).get("type") == "strategy_ploy":
        return "both"  # 战略计谋默认持续到转折点结束：双射两发都算
    limit = str((e.get("cost") or {}).get("limit") or "").strip()
    if limit and limit != "不限":
        return "both" if share_limited else "one"
    return "both"


def _raw_e(dist):
    """未截断的原始期望伤。"""
    return sum(x * p for x, p in dist.items())


def run_engine(panel, ctx, entries, shots, direction="attacker", base_entries=None):
    share = getattr(ctx, "share_limited", False)
    full = list(entries) + [e for e in (base_entries or []) if e not in entries]
    atk_e = [e for e in full if e.get("side") == "attacker"]
    def_e = [e for e in full if e.get("side") == "defender"]
    ac_all = compose_attacker([eff_effect(e, ctx) for e in atk_e])
    dc_all = compose_defender([eff_effect(e, ctx) for e in def_e])
    base = apply_injured(panel.base_kwargs(), ctx, ac_all)
    injured_hit = bool(ctx is not None and ctx.flag("injured") is True
                       and not ac_all.get("ignore_injured"))
    scen = scenario_kwargs(ctx)
    dropped_all = []
    results = []
    placed = False
    strict_one = [e for e in entries if entry_duration(e, False) == "one"]
    if max(1, shots) == 2 and any(entry_duration(e, share) == "one" for e in entries):
        # 单发（限次/单次）条目只作用于其中一发：攻/守各自择优放置。
        # 四种放置组合都算：攻方放第1/2发 × 守方挡第1/2发。
        a_short = compose_attacker([eff_effect(e, ctx) for e in atk_e
                                    if entry_duration(e, share) == "one"])
        d_short = compose_defender([eff_effect(e, ctx) for e in def_e
                                    if entry_duration(e, share) == "one"])
        ac_long = compose_attacker([eff_effect(e, ctx) for e in atk_e
                                    if entry_duration(e, share) == "both"])
        dc_long = compose_defender([eff_effect(e, ctx) for e in def_e
                                    if entry_duration(e, share) == "both"])
        variants = expand_kwargs(base, scen, ac_long, dc_long,
                                 injured_hit=injured_hit)
        crit_norm_active = bool(dc_long["crit_damage_as_normal"])
        for kw, note in variants:
            kw, dropped = _engine_filter(dict(kw))
            dropped_all += dropped
            d00 = eng.shoot_dist(**kw)
            kw_a, dr1 = _engine_filter(_crit_as_normal_guard(
                merge_attacker(dict(kw), a_short), crit_norm_active))
            d10 = eng.shoot_dist(**kw_a)
            kw_d, dr2 = _engine_filter(merge_defender(dict(kw), d_short,
                                                      injured_hit=injured_hit))
            d01 = eng.shoot_dist(**kw_d)
            kw_ad, dr3 = _engine_filter(_crit_as_normal_guard(
                merge_defender(merge_attacker(dict(kw), a_short), d_short,
                               injured_hit=injured_hit), crit_norm_active))
            d11 = eng.shoot_dist(**kw_ad)
            dropped_all += dr1 + dr2 + dr3
            for seq in ([d11, d00], [d10, d01], [d01, d10], [d00, d11]):
                kill, edmg, _h = eng.volley(seq, ctx.hp)
                raw = sum(_raw_e(d) for d in seq)
                results.append((kill, edmg, kw, note, raw))
        placed = True
    else:
        variants = expand_kwargs(base, scen, ac_all, dc_all,
                                 injured_hit=injured_hit)
        for kw, note in variants:
            kw, dropped = _engine_filter(dict(kw))
            dropped_all += dropped
            dist = eng.shoot_dist(**kw)
            kill, edmg, _hp = eng.volley([dist] * max(1, shots), ctx.hp)
            results.append((kill, edmg, kw, note, _raw_e(dist) * max(1, shots)))
    kill, edmg, _kw, _note, raw, why = pick_variant(results, direction)
    if placed:
        why = (why + "；" if why else "") + "只作用于一发（攻守各自择优放置）"
    elif share and strict_one and max(1, shots) == 2:
        why = (why + "；" if why else "") + "双发同享读法：限次条目按两发同享（旧手册读法）"
    if dropped_all:
        why = (why + " " if why else "") + \
            "引擎暂不支持以下增补参数，按无处理：%s" % "、".join(sorted(set(dropped_all)))
    return kill, edmg, raw, why.strip()


def run_engine_legacy(panel, ctx, entries, shots, direction, old, base_entries=None):
    """旧引擎对照。与默认路径同一套场景合成（哪些条目作用在哪一发），只是最后调用
    旧引擎：单发（限次）条目在双射时只作用于一发（攻/守各自择优放置），两发条目
    构成基线。旧引擎不支持的参数按无处理并回报。"""
    share = getattr(ctx, "share_limited", False)
    full = list(entries) + [e for e in (base_entries or []) if e not in entries]
    atk_e = [e for e in full if e.get("side") == "attacker"]
    def_e = [e for e in full if e.get("side") == "defender"]
    ac = compose_attacker([eff_effect(e, ctx) for e in atk_e])
    dc = compose_defender([eff_effect(e, ctx) for e in def_e])
    base = apply_injured(panel.base_kwargs(), ctx, ac)
    scen = scenario_kwargs(ctx)
    atk_long = [e for e in atk_e if entry_duration(e, share) == "both"]
    def_long = [e for e in def_e if entry_duration(e, share) == "both"]
    atk_one = [e for e in atk_e if entry_duration(e, share) == "one"]
    def_one = [e for e in def_e if entry_duration(e, share) == "one"]
    ac_long = compose_attacker([eff_effect(e, ctx) for e in atk_long])
    dc_long = compose_defender([eff_effect(e, ctx) for e in def_long])
    ac_one = compose_attacker([eff_effect(e, ctx) for e in atk_one])
    dc_one = compose_defender([eff_effect(e, ctx) for e in def_one])
    kw = dict(A=base["A"], hit=base["hit"], dmg_n=base["dmg_n"],
              dmg_c=base["dmg_c"], save=base["save"])
    for k in ("lethal", "pierce", "pierce_crits", "saturate", "severe",
              "rending", "punishing", "relentless", "ceaseless"):
        if base.get(k):
            kw[k] = base[k]
    if base.get("dev"):
        kw["dev"] = base["dev"]
    if base.get("accurate"):
        kw["auto_norm"] = base["accurate"]
    bal = 1 if (base.get("balanced") or ac_long["balanced"]) else 0
    if ac_long["lethal"] is not None:
        kw["lethal"] = min(kw["lethal"], ac_long["lethal"]) if kw.get("lethal") else ac_long["lethal"]
    if ac_long["pierce"]:
        kw["pierce"] = max(kw.get("pierce") or 0, ac_long["pierce"])
    if ac_long["pierce_crits"]:
        kw["pierce_crits"] = max(kw.get("pierce_crits") or 0, ac_long["pierce_crits"])
    if ac_long["dev"]:
        kw["dev"] = max(kw.get("dev") or 0, ac_long["dev"])
    if ac_long["accurate"]:
        kw["auto_norm"] = max(kw.get("auto_norm") or 0, ac_long["accurate"])
    for b in ("saturate", "severe", "rending", "punishing", "relentless", "ceaseless"):
        if ac_long[b]:
            kw[b] = True
    kw["balance"] = bal + ac_long["reroll_one"]
    if ac_long["hit_improve"]:
        kw["hit"] = max(2, kw["hit"] - ac_long["hit_improve"])
    if ac_long["attack_add"]:
        kw["A"] += ac_long["attack_add"]
    if ac_long["crit_d3"]:
        kw["crit_d3"] = sorted(ac_long["crit_d3"])[0]
    kw["in_cover"] = scen["in_cover"]
    kw["obscured"] = scen["obscured"] and not dc["cannot_be_obscured"]
    missing = []
    if scen["smoke"]:
        missing.append("烟雾降穿")
    if len(dc["def_reroll"]) > 0:
        missing.append("守方重投")
    if dc["save_add"]:
        missing.append("豁免改善")
    if dc["cover_save_crit"] or dc["cover_improve"] or dc["cover_save_add"]:
        missing.append("掩体豁免增加/留成暴成")
    if dc["dmg_reduce"]:
        missing.append("逐颗减伤")
    if dc["pierce_only_on_crit"]:
        missing.append("普成失去穿刺")
    if dc["ignore_pierce_saturate"]:
        missing.append("无视穿刺与饱和")
    if ac["brutal"] or base.get("brutal"):
        missing.append("严酷打击")
    if ac["dmg_add_n"] or ac["dmg_add_c"]:
        missing.append("伤害平加")
    if dc["dmg_cap"] is not None:
        missing.append("伤害封顶")

    def _ldist(extra_ac=None, extra_dc=None):
        kw2 = dict(kw)
        if extra_ac:
            if extra_ac["lethal"] is not None:
                kw2["lethal"] = min(kw2["lethal"], extra_ac["lethal"]) if kw2.get("lethal") else extra_ac["lethal"]
            for k_ in ("pierce", "pierce_crits", "dev"):
                kw2[k_] = max(kw2.get(k_) or 0, extra_ac[k_])
            if extra_ac["accurate"]:
                kw2["auto_norm"] = max(kw2.get("auto_norm") or 0, extra_ac["accurate"])
            for b_ in ("saturate", "severe", "rending", "punishing",
                       "relentless", "ceaseless"):
                if extra_ac[b_]:
                    kw2[b_] = True
            kw2["balance"] = kw2.get("balance", 0) + extra_ac["reroll_one"]
            if extra_ac["hit_improve"]:
                kw2["hit"] = max(2, kw2["hit"] - extra_ac["hit_improve"])
            if extra_ac["attack_add"]:
                kw2["A"] += extra_ac["attack_add"]
            if extra_ac["crit_d3"]:
                kw2["crit_d3"] = sorted(extra_ac["crit_d3"])[0]
        if extra_dc:
            kw2["obscured"] = kw2["obscured"] or extra_dc["counts_as_obscured"]
            kw2["in_cover"] = kw2["in_cover"] or extra_dc["counts_as_in_cover"] is not None
        return old.shoot_dist(**kw2)

    def _raw_e(dist):
        return sum(x * p for x, p in dist.items())

    d00 = _ldist()
    if max(1, shots) == 2 and (atk_one or def_one):
        # 单发条目只作用于一发：四种放置组合都算（攻方放第1/2发 × 守方挡第1/2发）
        d11 = _ldist(ac_one, dc_one)
        d10 = _ldist(ac_one, None)
        d01 = _ldist(None, dc_one)
        results = []
        for seq in ([d11, d00], [d10, d01], [d01, d10], [d00, d11]):
            kill, edmg, _h = old.volley(seq, ctx.hp)
            results.append((kill, edmg, kw, "", sum(_raw_e(d) for d in seq)))
        kill, edmg, _kw, _n, raw, _why = pick_variant(results, direction)
        return (kill, edmg, raw,
                missing + ["单发条目只作用于一发（攻守各自择优放置）"])
    kill, edmg, _hp = old.volley([d00] * max(1, shots), ctx.hp)
    return kill, edmg, _raw_e(d00) * max(1, shots), missing


def row_of(label, entries, panel, ctx, ac, dc, shots, old=None, base_kill=None,
           direction="attacker", base_entries=None, leg=None):
    leg_st, why, how = legality_check(panel, ac, ctx, dc, leg=leg)
    cost_toks = []
    for x in (entry_cost(e) for e in entries):
        if x and x != "—":
            cost_toks.extend(t for t in x.split("·") if t)
    cost = "·".join(dict.fromkeys(cost_toks)) or ""
    prereq_all = []
    for x in (setup_note(e, ctx.by_id) for e in entries):
        if x:
            prereq_all.extend(t for t in x.split("；") if t)
    row = {"label": label, "buffs": [entry_label(e) for e in entries],
           "cost": cost,
           "prereq": "；".join(dict.fromkeys(prereq_all)),
           "legality": leg_st, "legality_why": why, "legality_how": how,
           "kill": None, "edmg": None, "raw_edmg": None, "delta": None, "note": ""}
    if leg_st == "blocked":
        return row
    if old is not None:
        kill, edmg, raw, missing = run_engine_legacy(panel, ctx, entries, shots,
                                                     direction, old,
                                                     base_entries=base_entries)
        if missing:
            row["note"] = "旧引擎不支持：%s（按无处理）" % "、".join(sorted(set(missing)))
    else:
        kill, edmg, raw, note = run_engine(panel, ctx, entries, shots, direction,
                                           base_entries=base_entries)
        if note:
            row["note"] = note
    if leg_st == "ok" and why:
        row["note"] = (row["note"] + "；" if row["note"] else "") + why
    elif leg_st == "unknown" and ("合法性条款" in why):
        row["note"] = (row["note"] + "；" if row["note"] else "") + \
            "合法性待确认：%s" % why
    row["kill"], row["edmg"], row["raw_edmg"] = kill, edmg, raw
    if base_kill is not None and kill is not None:
        row["delta"] = kill - base_kill
    return row


def _leg_ctx_of(buckets):
    """gather 的合法性桶 → legality_check 的 leg 参数（39）。"""
    return {
        "deny": [entry_label(e) for e in buckets.get("leg_deny") or []],
        "light_cover": [entry_label(e) for e in buckets.get("leg_light_cover") or []],
        "deny_unknown": [(entry_label(e), "；".join(merge_prompts(sorted(set(p or [])))))
                         for e, p in buckets.get("leg_deny_unknown") or []],
        "light_cover_unknown": [(entry_label(e), "；".join(merge_prompts(sorted(set(p or [])))))
                                for e, p in buckets.get("leg_light_cover_unknown") or []],
    }


def _leg_hdr_text(leg_ctx):
    """表头一句话：本次可选性受哪些登记合法性条款影响（39）。"""
    parts = []
    if leg_ctx.get("deny"):
        parts.append("因〈%s〉不可选（隐蔽+掩体，优先于索敌/制高点，唯 2 寸内例外）"
                     % "、".join(leg_ctx["deny"]))
    if leg_ctx.get("light_cover"):
        parts.append("因〈%s〉可选（不借轻型地形作掩体，掩体豁免照留）"
                     % "、".join(leg_ctx["light_cover"]))
    for nm, _q in leg_ctx.get("deny_unknown") or []:
        parts.append("〈%s〉条件未知（若成立则不可选）" % nm)
    for nm, _q in leg_ctx.get("light_cover_unknown") or []:
        parts.append("〈%s〉条件未知（若成立则可选）" % nm)
    return "；".join(parts)


def _chain_effect(e, ctx):
    """--chain 的效果选择（67）：条目级 when 视为"用户点名即成立"，不再拦注入；
    变体选择仍按战况求值（第一个全真变体，未知回退基效果）。"""
    e2 = dict(e)
    e2["when"] = []
    return eff_effect(e2, ctx)


def compute_table(ctx, files, old=None):
    """主计算：裸面板 / 常驻 / T1~T4 逐条 / 全部可叠加 / 守方＋X / 待确认。"""
    panel = parse_panel(ctx.weapon, ctx.def_op)
    buckets = gather(files, ctx)
    ctx.by_id = buckets["by_id"]
    leg_ctx = _leg_ctx_of(buckets)
    hp = int(ctx.def_op.get("wounds") or 0)
    if hp <= 0:
        raise CalcError("守方特工血量缺失")
    if ctx.wounds_left is not None:
        if not (1 <= ctx.wounds_left <= hp):
            raise CalcError("--wounds-left 应在 1~%d 之间（目标满血 %d）" % (hp, hp))
        hp = int(ctx.wounds_left)
    ctx.hp = hp
    shots = 2 if ctx.double else 1
    reg_n, reg_note, sc_prompt, sc_pending, sc_reason = shoot_count_for(ctx, files)
    if sc_pending and not ctx.double:
        shots = 1  # 射击次数条件待确认：按单射算并标明
    atk_t0 = [e for e in buckets["atk"] if e.get("tier") == T0]
    def_t0 = [e for e in buckets["def"] if e.get("tier") == T0]
    atk_opt = [e for e in buckets["atk"] if e.get("tier") != T0 and cost_ok(e, ctx)]
    def_opt = [e for e in buckets["def"] if e.get("tier") != T0 and cost_ok(e, ctx)]
    cp_short = [e for e in buckets["atk"] + buckets["def"]
                if e.get("tier") != T0 and not cost_ok(e, ctx)]

    ac_t0 = compose_attacker([eff_effect(e, ctx) for e in atk_t0])
    dc_t0 = compose_defender([eff_effect(e, ctx) for e in def_t0])
    ac_bare = compose_attacker([])
    dc_bare = compose_defender([])

    rows = [row_of("裸面板", [], panel, ctx, ac_bare, dc_bare, shots, old, leg=leg_ctx)]
    res_row = row_of("常驻", atk_t0 + def_t0, panel, ctx, ac_t0, dc_t0, shots, old,
                     base_entries=atk_t0 + def_t0, leg=leg_ctx)
    rows.append(res_row)
    base_kill = res_row["kill"]
    for e in atk_opt:
        ac = compose_attacker([eff_effect(x, ctx) for x in atk_t0] + [eff_effect(e, ctx)])
        rows.append(row_of(e.get("tier") or "?", [e], panel, ctx, ac, dc_t0, shots,
                           old, base_kill=base_kill,
                           base_entries=atk_t0 + def_t0, leg=leg_ctx))
    chain = list(atk_opt)
    for e in atk_opt:
        s = e.get("setup")
        ids = s if isinstance(s, list) else ([s] if s else [])
        for i in ids:
            pre = buckets["by_id"].get(i)
            if pre is not None and pre in buckets["atk"] and pre not in chain \
                    and pre not in atk_t0:
                chain.append(pre)
    if len(chain) > 1:
        ac_all = compose_attacker([eff_effect(x, ctx) for x in atk_t0 + chain])
        rows.append(row_of("全部可叠加", chain, panel, ctx, ac_all, dc_t0, shots,
                           old, base_kill=base_kill,
                           base_entries=atk_t0 + def_t0, leg=leg_ctx))
    def_rows = []
    for e in def_opt:
        dc2 = compose_defender([eff_effect(x, ctx) for x in def_t0] + [eff_effect(e, ctx)])
        def_rows.append(row_of("守方＋" + (e.get("tier") or "?"), [e], panel, ctx,
                               ac_t0, dc2, shots, old, base_kill=base_kill,
                               direction="defender",
                               base_entries=atk_t0 + def_t0, leg=leg_ctx))
    pend = []
    for e, prompts in buckets["atk_pend"]:
        ac = compose_attacker([eff_effect(x, ctx) for x in atk_t0] + [eff_effect(e, ctx)])
        r = row_of(e.get("tier") or "?", [e], panel, ctx, ac, dc_t0, shots, old,
                   base_kill=base_kill, leg=leg_ctx)
        r["prompts"] = prompts
        pend.append(r)
    for e, prompts in buckets["def_pend"]:
        dc2 = compose_defender([eff_effect(x, ctx) for x in def_t0] + [eff_effect(e, ctx)])
        r = row_of("守方＋" + (e.get("tier") or "?"), [e], panel, ctx, ac_t0, dc2,
                   shots, old, base_kill=base_kill, direction="defender",
                   base_entries=atk_t0 + def_t0, leg=leg_ctx)
        r["prompts"] = prompts
        r["assume"] = True
        pend.append(r)
    for cp_ in buckets.get("choice_pend") or []:
        e = cp_["entry"]
        if e.get("side") == "attacker":
            ac2 = compose_attacker([eff_effect(x, ctx) for x in atk_t0] +
                                   [eff_effect(e, ctx)])
            r = row_of(e.get("tier") or "?", [e], panel, ctx, ac2, dc_t0, shots,
                       old, base_kill=base_kill,
                       base_entries=atk_t0 + def_t0, leg=leg_ctx)
        else:
            dc2 = compose_defender([eff_effect(x, ctx) for x in def_t0] +
                                   [eff_effect(e, ctx)])
            r = row_of("守方＋" + (e.get("tier") or "?"), [e], panel, ctx, ac_t0,
                       dc2, shots, old, base_kill=base_kill, direction="defender",
                       base_entries=atk_t0 + def_t0, leg=leg_ctx)
        r["prompts"] = [cp_["prompt"]]
        r["assume"] = True
        pend.append(r)

    # 待确认行：给出各变体的"若成立"数值（各档），并按对常驻的影响排序（④）
    def _pred_desc(p_):
        k_ = p_.get("k")
        if k_ == "resource":
            return "资源至少 %s" % p_.get("min", 1)
        if k_ == "target_in_cover":
            return "目标在掩体" if p_.get("v") else "目标不在掩体"
        if k_ == "target_order":
            return "目标%s命令" % ("交战" if p_.get("v") == "engage" else "隐蔽")
        if k_ == "flag":
            return FLAG_PROMPTS.get(p_.get("name") or "", "「%s」" % p_.get("name")).rstrip("？")
        if k_ == "target_within":
            return "目标 %s 寸内" % p_.get("v")
        if k_ == "target_lower_by_min":
            return "目标至少低 %s 寸" % p_.get("v")
        if k_ == "range_max":
            return "射程 ≤%s 寸" % p_.get("v")
        if k_ == "range_min":
            return "射程 ≥%s 寸" % p_.get("v")
        if k_ == "range_gt":
            return "射程 >%s 寸" % p_.get("v")
        if k_ == "range_lt":
            return "射程 <%s 寸" % p_.get("v")
        if k_ == "target_obscured":
            return "目标被遮挡" if p_.get("v") else "目标未被遮挡"
        if k_ == "target_in_attacker_territory":
            return "目标在攻方领土"
        if k_ == "tp_min":
            return "转折点 ≥%s" % p_.get("v")
        if k_ == "tp_max":
            return "转折点 ≤%s" % p_.get("v")
        if k_ == "target_keyword_any":
            return "目标带关键词 %s" % "、".join(p_.get("v") or [])
        if k_ == "target_token":
            return "有「%s」指示物" % (p_.get("name") or p_.get("v"))
        if k_ == "friendly_within":
            return "%s 寸内有友军" % p_.get("v")
        return ""

    def _variant_tiers(e_):
        tiers = []
        for i_, va in enumerate(e_.get("variants") or [], 1):
            vw_, _vp = eval_when(va.get("when") or [], ctx)
            if vw_ != "unknown":
                continue
            e2 = dict(e_)
            e2["when"] = []  # 假设条目级 when 全真
            e2["effect"] = va.get("effect") or {}
            descs = [_pred_desc(p_) for p_ in (va.get("when") or [])]
            descs = [x for x in descs if x]
            label = "若变体 %d 成立（%s）" % (i_, "；".join(descs) or "条件满足")
            if e_.get("side") == "defender":
                dc3 = compose_defender([eff_effect(x, ctx) for x in def_t0] +
                                       [eff_effect(e2, ctx)])
                r2 = row_of("待确认", [e2], panel, ctx, ac_t0, dc3, shots, old,
                            direction="defender", base_entries=atk_t0 + def_t0,
                            leg=leg_ctx)
            else:
                ac3 = compose_attacker([eff_effect(x, ctx) for x in atk_t0] +
                                       [eff_effect(e2, ctx)])
                r2 = row_of(e_.get("tier") or "?", [e2], panel, ctx, ac3, dc_t0,
                            shots, old, base_entries=atk_t0 + def_t0, leg=leg_ctx)
            tiers.append({"label": label, "kill": r2["kill"], "edmg": r2["edmg"]})
        return tiers

    for r_ in pend:
        src_e = None
        for e2_ in buckets["atk_pend"] + buckets["def_pend"]:
            if entry_label(e2_[0]) in r_["buffs"] or e2_[0].get("id") in                     [b for b in r_["buffs"]]:
                src_e = e2_[0]
                break
        if src_e is None:
            for cp_ in buckets.get("choice_pend") or []:
                if cp_["entry"].get("id") and cp_["entry"]["id"] in r_["buffs"] or \
                        entry_label(cp_["entry"]) in r_["buffs"]:
                    src_e = cp_["entry"]
                    break
        r_["tiers"] = _variant_tiers(src_e) if (src_e is not None and
                                                src_e.get("variants")) else []
    base_k, base_e = res_row["kill"], res_row["edmg"]

    def _impact(r_):
        if r_.get("kill") is None:
            return (-1.0, -1.0)
        return (abs((r_["kill"] or 0.0) - (base_k or 0.0)),
                abs((r_["edmg"] or 0.0) - (base_e or 0.0)) /
                max(1.0, float(ctx.hp or 10)))
    pend.sort(key=_impact, reverse=True)

    # 战况未知项：按未生效计算；单点给出"若成立"（常驻口径）对照
    scen_alt = []
    for prompt, key in unknown_scen_facts(ctx):
        if key == "cover":
            alt = scenario_kwargs(ctx, assume_cover=True)
        elif key == "obscured":
            alt = scenario_kwargs(ctx, assume_obscured=True)
        elif key == "smoke":
            alt = scenario_kwargs(ctx, assume_smoke=True)
        else:
            alt = None
        if alt is None:
            scen_alt.append({"prompt": prompt, "kill": None, "edmg": None})
            continue
        kw = apply_injured(dict(panel.base_kwargs()), ctx, ac_t0)
        kw.update(alt)
        merge_attacker(kw, ac_t0)
        kw = merge_defender(kw, dc_t0,
                            injured_hit=bool(ctx.flag("injured") is True
                                             and not ac_t0.get("ignore_injured")))
        dist = eng.shoot_dist(**kw)
        kill, edmg, _h = eng.volley([dist] * shots, ctx.hp)
        scen_alt.append({"prompt": prompt, "kill": kill, "edmg": edmg})

    # "只列不算"汇总（66）：聚合所有已生效档位（不只 T0 常驻）
    ac_eff = compose_attacker([eff_effect(e, ctx) for e in buckets["atk"]])
    res = {"panel": panel, "rows": rows, "def_rows": def_rows, "pending": pend,
            "scen_alt": scen_alt,
            "list_only": sorted(set(ac_t0["list_only"] + ac_eff["list_only"])),
            "legality_hdr": _leg_hdr_text(leg_ctx),
            "uncomputed": [{"id": e.get("id"), "name": entry_label(e),
                            "side": e.get("side"), "tier": e.get("tier"),
                            "affects": e.get("affects"),
                            "cost": entry_cost(e),
                            "tag": tag, "prompt": (prompts or [""])[0]}
                           for e, tag, prompts in buckets["uncomputed"]],
            "cp_short": [entry_label(e) for e in cp_short],
            "shots": shots, "hp": hp,
            "reg_shots": reg_n, "reg_shots_note": reg_note,
            "shots_pending": sc_prompt if sc_pending else None,
            "shots_reason": sc_reason,
            "atk_t0": [entry_label(e) for e in atk_t0],
            "def_t0": [entry_label(e) for e in def_t0]}
    if ctx.chain:
        # 条目 id 解析：完整 id / <队>:<名> / <队代码>:<名> / 裸名（歧义报错）
        id_map, bare_map = {}, {}
        for rid in ctx.by_id:
            id_map[rid.lower()] = rid
            if ":" in rid:
                tp, np_ = rid.split(":", 1)
                id_map.setdefault("%s:%s" % (tp.lower(), np_.lower()), rid)
                id_map.setdefault("%s:%s" % (team_code(tp).lower(), np_.lower()), rid)
                bare_map.setdefault(np_.lower(), []).append(rid)
        named, miss = [], []
        for i_ in ctx.chain:
            key = i_.strip().lower()
            rid = id_map.get(key)
            if rid is None and key in bare_map:
                if len(bare_map[key]) > 1:
                    raise CalcError("--chain 条目 %r 在多个登记表里同名：%s"
                                    % (i_, "、".join(bare_map[key])))
                rid = bare_map[key][0]
            if rid is None:
                miss.append(i_)
            else:
                named.append(ctx.by_id[rid])
        if miss:
            raise CalcError("--chain 找不到条目 id：%s（用登记表里的完整 id）"
                            % "、".join(miss))
        # applies 严格校验（67）：特工/武器不匹配报错并列原因；when 不拦（点名即成立）
        mismatch = []
        for e_ in named:
            side_ = e_.get("side")
            op_, slug_ = (ctx.atk_op, ctx.atk_team[0]) if side_ == "attacker" \
                else (ctx.def_op, ctx.def_team[0])
            rs = applies_mismatch_reasons(e_, op_, slug_,
                                          ctx.weapon if side_ == "attacker" else None)
            if rs:
                mismatch.append("%s：%s" % (e_.get("id") or "?", "；".join(rs)))
        if mismatch:
            raise CalcError("--chain 条目不适用于当前特工/武器：%s" % "；".join(mismatch))
        unverified = []
        for e_ in named:
            st_w, prompts_w = eval_when(e_.get("when") or [], ctx)
            if st_w != "yes":
                unverified.extend(prompts_w or
                                  [_prompt_of(p) for p in (e_.get("when") or [])])
        def_base = [] if ctx.no_def_t0 else list(def_t0)
        chain_entries = named + [e for e in def_base if e not in named]
        bare_row = row_of("裸面板", [], panel, ctx, ac_bare, dc_bare, shots, old,
                          leg=leg_ctx)
        ac_chain = compose_attacker([_chain_effect(e, ctx) for e in named])
        dc_chain = compose_defender([_chain_effect(e, ctx) for e in chain_entries
                                     if e.get("side") == "defender"])
        chain_row = row_of("链", named, panel, ctx, ac_chain, dc_chain, shots, old,
                           base_kill=bare_row["kill"], base_entries=chain_entries,
                           leg=leg_ctx)
        if def_base:
            chain_row["note"] = (chain_row["note"] + "；" if chain_row["note"] else "") + \
                "含守方常驻（T0）"
        if unverified:
            chain_row["note"] = (chain_row["note"] + "；" if chain_row["note"] else "") + \
                "链行未校验的条件（按已成立算）：%s" % "；".join(dict.fromkeys(unverified))
        res["rows"] = [bare_row, chain_row]
        res["def_rows"] = []
        res["list_only"] = sorted(set(res["list_only"] + ac_chain["list_only"]))

    if ctx.chain:
        res["rows"] = [bare_row, chain_row]
        res["def_rows"] = []
    return res


# ==========================================================================
# 输出
# ==========================================================================

def context_desc(ctx):
    bits = []
    if ctx.order:
        bits.append("命令=%s" % ("交战" if ctx.order == "engage" else "隐蔽"))
    if ctx.cover:
        bits.append("掩体=%s" % {"none": "无", "light": "轻", "heavy": "重"}[ctx.cover])
    if ctx.obscured is not None:
        bits.append("遮挡=%s" % ("有" if ctx.obscured else "无"))
    if ctx.smoke is not None:
        bits.append("烟雾=%s" % ("有" if ctx.smoke else "无"))
    if ctx.range is not None:
        bits.append("射程=%g寸" % ctx.range)
    if ctx.within is not None:
        bits.append("距离=%g寸" % ctx.within)
    if ctx.vantage is not None:
        bits.append("制高点=%s" % ("是" if ctx.vantage else "否"))
    if ctx.lower_by is not None:
        bits.append("低%g寸" % ctx.lower_by)
    if ctx.tokens:
        bits.append("指示物=%s" % "、".join(sorted(ctx.tokens)))
    if ctx.flags:
        bits.append("开关=%s" % "、".join(sorted(ctx.flags)))
    if ctx.tp is not None:
        bits.append("转折点=%d" % ctx.tp)
    if ctx.territory is not None:
        bits.append("攻方领土=%s" % ("是" if ctx.territory else "否"))
    if ctx.friendlies:
        bits.append("友军=%s" % "、".join("%s:%g寸" % ("+".join(k), v)
                                          for k, v in ctx.friendlies))
    if ctx.cp is not None:
        bits.append("CP=%d" % ctx.cp)
    if not bits:
        return "（未提供，全部未知）"
    return " ".join(bits) + "（未提供者＝未知）"


def team_label(slug_team, op):
    slug, t = slug_team
    return "%s:%s %s/%s" % (team_code(slug), op_display(op, slug),
                            (t.get("name") or {}).get("zh") or "?",
                            (op.get("name") or {}).get("en") or "?")


def data_date(ctx, files):
    ds = []
    for slug, t in (ctx.atk_team, ctx.def_team):
        d = team_data_date(t)
        if not d and os.path.exists(os.path.join(SITE_TEAMS_DIR, slug + ".json")):
            d = team_data_date(load_json(os.path.join(SITE_TEAMS_DIR, slug + ".json")))
        if d:
            ds.append(d)
    for f in files:
        d = ((f.get("provenance") or {}).get("fetched"))
        if d:
            ds.append(d)
    return max(ds) if ds else "未知"


# 分隔符用 ASCII（全角"｜"自身占 2 列）；列宽合计 94，加分隔 6 列＝整行 100 列
COLS = (10, 24, 12, 9, 8, 9, 22)


def fmt_row(r):
    if r["legality"] == "blocked":
        cells = [r["label"], "、".join(r["buffs"]) or "—", r["cost"] or "",
                 "不可选", "", "", trunc(r["legality_why"], COLS[6])]
    else:
        cells = [r["label"], "、".join(r["buffs"]) or "—", r["cost"] or "",
                 pct(r["kill"]) if r["kill"] is not None else "?",
                 f2(r["edmg"]) if r["edmg"] is not None else "?",
                 pp(r["delta"]) if r.get("delta") is not None else "",
                 r["prereq"]]
    return "|".join(pad(c, w) for c, w in zip(cells, COLS))


def render_table(ctx, res, files, quote=False):
    """输出：表头 → 数值表（短标签）→ 各行说明（完整信息，折行缩进）→
    需要你确认的前提 → 适用但未算 → 只列不算 → 其他备注 → 英文原文。"""
    out = []
    hdr1 = "攻方 %s｜武器 %s｜守方 %s" % (
        team_label(ctx.atk_team, ctx.atk_op), ctx.weapon["name"]["en"],
        team_label(ctx.def_team, ctx.def_op))
    hdr2 = "战况 %s" % context_desc(ctx)
    eng_txt = "旧引擎对照（口径差异见 ENGINE.md）" if ctx.legacy else ENGINE_VERSION
    hdr3 = "引擎 %s｜数据 %s｜%s｜目标血量 %d" % (
        eng_txt, data_date(ctx, files),
        "双射" if res["shots"] == 2 else "单射", res["hp"])
    out += wrap_cn(hdr1) + wrap_cn(hdr2) + wrap_cn(hdr3)
    if res.get("legality_hdr"):
        out += wrap_cn("可选性条款：%s" % res["legality_hdr"])
    reg = res.get("reg_shots") or 1
    if res.get("shots_pending"):
        out += wrap_cn("射击次数条件待确认：%s（按单射计算；加 --double 可强制双射）"
                       % res["shots_pending"])
    elif res.get("shots_reason") and res["shots"] == 1:
        out += wrap_cn("射击次数按 1 次：%s（加 --double 可强制双射）"
                       % res["shots_reason"])
    elif reg >= 2 and res["shots"] == 1:
        out += wrap_cn("该特工登记射击次数 n=%d（可双射）；加 --double 算双射。%s"
                       % (reg, ("备注：" + res["reg_shots_note"])
                          if res.get("reg_shots_note") else ""))
    elif reg < res["shots"]:
        out += wrap_cn("注意：该特工登记射击次数 n=%d，仍按 --double 算 %d 枪。"
                       % (reg, res["shots"]))
    out.append("")

    # ---- 数值表（短标签；完整信息在「各行说明」） ----
    COLS2 = (6, 12, 10, 8, 9, 10, 16)
    out.append("数值表（编号对应下方「各行说明」；不可选的行无数值；"
               "期望伤＝有效伤，截断到目标剩余血量）：")
    out.append("|".join(pad(h, w) for h, w in
                         zip(("编号", "档", "杀率", "期望伤", "原始期望", "Δ杀率", "备注"),
                             COLS2)))
    out.append("-" * (sum(COLS2) + len(COLS2) - 1))

    def short_tag(r):
        if r["legality"] == "blocked":
            return "不可选"
        tags = []
        note = r.get("note") or ""
        if "只作用于一发" in note:
            tags.append("只作用于一发")
        if note.startswith("旧引擎"):
            tags.append("旧引擎对照")
        if r["legality"] == "unknown":
            tags.append("可选性待确认")
        if "引擎暂不支持" in note:
            tags.append("部分效果未算*")
        return "；".join(tags)

    numbered = []
    no = 0
    for r in res["rows"] + res["def_rows"]:
        no += 1
        r["no"] = no
        numbered.append((no, r))
        if r["legality"] == "blocked":
            kc_, ec_, rc_ = "不可选", "—", "—"
        else:
            kc_ = pct(r["kill"]) if r["kill"] is not None else "?"
            ec_ = f2(r["edmg"]) if r["edmg"] is not None else "?"
            rc_ = f2(r["raw_edmg"]) if r.get("raw_edmg") is not None else "?"
        delta_c = pp(r["delta"]) if r.get("delta") is not None else ""
        cells = ["[%d]" % no, r["label"], kc_, ec_, rc_, delta_c,
                 short_tag(r)]  # 备注列是短标签集合，长度可控，不截断
        out.append("|".join(pad(c, w) for c, w in zip(cells, COLS2)))
    out.append("")

    # ---- 各行说明（完整信息） ----
    out.append("各行说明：")
    for no_, r in numbered:
        head = "[%d] %s" % (no_, r["label"])
        if r["legality"] == "blocked":
            out += wrap_cn("%s 不可选：%s" % (head, r["legality_why"]), indent="")
            if r.get("legality_how"):
                out += _indented("怎样才能打到：%s" % r["legality_how"])
            if r["buffs"]:
                out += _indented("涉及强化：%s" % "、".join(r["buffs"]))
            if r.get("cost"):
                out += _indented("代价：%s" % r["cost"])
            continue
        segs = ["%s 生效强化：%s" % (head, "、".join(r["buffs"]) or "—"),
                "代价：%s" % (r["cost"] or "—")]
        if r["prereq"]:
            segs.append("前提：%s" % r["prereq"])
        if r.get("note"):
            segs.append("备注：%s" % r["note"])
        for i_, line_ in enumerate(segs):
            if i_ == 0:
                out += wrap_cn(line_)
            else:
                out += _indented(line_)
    out.append("")

    # ---- 需要你确认的前提（按对常驻的影响排序） ----
    if res["pending"] or res["scen_alt"]:
        out.append("需要你确认的前提（按对「常驻」的影响从大到小排序；数值均为假设成立）：")
        for r in res["pending"]:
            q = "；".join(merge_prompts(sorted(set(r.get("prompts") or []))))
            num = ("杀率 %s／期望伤 %s" % (pct(r["kill"]), f2(r["edmg"]))) \
                if r["kill"] is not None else "不可选"
            tag = "若已选派" if any("选派" in p for p in (r.get("prompts") or [])) \
                else "假设成立"
            out += wrap_cn("  [%s] %s → %s（%s）" %
                           (r["label"], "、".join(r["buffs"]), num, tag), indent="")
            if q:
                out += _indented("问：" + q, indent="      ")
            for t in r.get("tiers") or []:
                if t["kill"] is not None:
                    out += _indented("各档：%s → 杀率 %s／期望伤 %s" %
                                     (t["label"], pct(t["kill"]), f2(t["edmg"])),
                                     indent="      ")
        for sa in res["scen_alt"]:
            if sa["kill"] is not None:
                out += _indented("  战况若成立（常驻口径）：%s → 杀率 %s／期望伤 %s"
                               % (sa["prompt"], pct(sa["kill"]), f2(sa["edmg"])), indent="  ")
            else:
                out += _indented("  战况未知：%s（按未生效计算，不影响分档）"
                               % sa["prompt"], indent="  ")
        out.append("")

    # ---- 适用但未算 ----
    if res["uncomputed"]:
        out.append("适用但未算：")
        for u in res["uncomputed"]:
            bits = ["  %s [%s %s]" % (u["name"],
                                      "攻" if u["side"] == "attacker" else "守",
                                      u["tier"] or "?")]
            reason = AFFECTS_ZH.get(u.get("affects"))
            if reason:
                bits.append(reason)
            if u.get("cost") and u["cost"] != "—":  # 42：非数值条目也显示 CP/AP 代价
                bits.append("代价：%s" % u["cost"])
            if u["tag"]:
                bits.append(u["tag"])
            if u["prompt"]:
                bits.append("问：%s" % u["prompt"])
            out += _indented("，".join(b for b in bits if b), indent="  ")
        out.append("")
    if res["list_only"]:
        out += _indented("引擎不支持、只列不算的效果：" + "；".join(res["list_only"]))
        out.append("")
    if res["cp_short"]:
        out += _indented("CP 不足未算（--cp %d）：%s" % (ctx.cp, "、".join(res["cp_short"])))
        out.append("")
    if res["panel"].unsupported:
        out += _indented("武器面板未建模规则：" +
                        "；".join("%s（%s）" % (x, z) for x, z in res["panel"].unsupported))
        out.append("")
    if res["panel"].unparsed:
        out += _indented("武器面板未识别规则（不影响计算）：" +
                        "、".join(res["panel"].unparsed))
        out.append("")
    if quote:
        out.append("生效强化原文（英文）：")
        active = {b for r in res["rows"] + res["def_rows"] + res["pending"]
                  for b in r["buffs"]}
        for _f, e in iter_entries(files):
            nm = entry_label(e)
            if nm in active:
                out += _indented("  [%s|%s] %s" % (nm, entry_label_en(e),
                                 (e.get("text_en") or "").strip()), indent="  ")
        out.append("")
    return "\n".join(out)


def render_all_targets(ctx, files, old=None):
    """守方全队逐个一行（常驻口径）。"""
    atkslug, dfnslug = ctx.atk_team[0], ctx.def_team[0]
    lines = []
    for op in ctx.def_team[1]["operatives"]:
        ctx.def_op = op
        try:
            res = compute_table(ctx, files, old)
            r = res["rows"][1]
            if r["legality"] == "blocked":
                lines.append("%s:%s  不可选（%s）" % (team_code(dfnslug),
                              op_display(op, dfnslug), r["legality_why"]))
            else:
                lines.append("%s:%s  杀率 %s  期望伤 %s" % (team_code(dfnslug),
                              op_display(op, dfnslug), pct(r["kill"]), f2(r["edmg"])))
        except CalcError as ex:
            lines.append("%s:%s  跳过（%s）" % (team_code(dfnslug),
                          op_display(op, dfnslug), ex))
    return "\n".join(lines)


def result_json(ctx, res, files):
    panel = res["panel"]

    def rowj(r):
        d = dict(r)
        d["prompts"] = list(r.get("prompts") or [])
        return d
    return {
        "attacker": {"id": ctx.atk_op.get("id"), "weapon": ctx.weapon["name"]["en"],
                     "A": panel.A, "hit": panel.hit,
                     "dmg": "%d/%d" % (panel.dmg_n, panel.dmg_c),
                     "target_save": panel.save, "target_wounds": res["hp"]},
        "context": context_desc(ctx),
        "engine": "legacy" if ctx.legacy else ENGINE_VERSION,
        "shots": res["shots"],
        "rows": [rowj(r) for r in res["rows"]],
        "defender_rows": [rowj(r) for r in res["def_rows"]],
        "pending": [rowj(r) for r in res["pending"]],
        "scenario_alternatives": res["scen_alt"],
        "uncomputed": res["uncomputed"],
        "list_only_effects": res["list_only"],
        "cp_short": res["cp_short"],
        "weapon_unsupported_rules": [s for s, _ in panel.unsupported],
        "weapon_unparsed_rules": panel.unparsed,
    }


# ==========================================================================
# --validate：校验 kt_buffs/*.json（含 _fixtures 顶层夹具；negative/ 除外）
# ==========================================================================

def _norm_text(s):
    s = (s or "").replace("\u2019", "'").replace("\u2018", "'") \
        .replace("\u201c", '"').replace("\u201d", '"') \
        .replace("\u00a0", " ").replace("\u2013", "-").replace("\u2014", "-")
    return re.sub(r"\s+", " ", s).strip().lower()


def _collect_json_strings(x, out):
    if isinstance(x, str):
        out.append(x)
    elif isinstance(x, list):
        for i in x:
            _collect_json_strings(i, out)
    elif isinstance(x, dict):
        for v in x.values():
            _collect_json_strings(v, out)


def _resolve_anchor(anchor):
    """→ (可检文本列表, found)。fixture:// 跳过；找不到文件 found=False。"""
    if not anchor:
        return None, False
    if anchor.startswith("fixture://"):
        return None, True  # 手写夹具：跳过逐字核对
    path = anchor
    frag = None
    if "#" in anchor:
        path, frag = anchor.split("#", 1)
    m_ln = re.search(r":(\d+)$", path)
    if m_ln and not path.endswith(".json"):
        frag = frag or m_ln.group(1)  # "存档.txt:行号" 形式
        path = path[:m_ln.start()]
    fp = path if os.path.isabs(path) else os.path.join(HERE, path)
    if not os.path.exists(fp) and os.path.exists(os.path.join(BASE, path)):
        fp = os.path.join(BASE, path)
    if not os.path.exists(fp):
        return None, False
    if fp.endswith(".json"):
        try:
            d = load_json(fp)
        except Exception:
            return None, False
        if frag:
            cur = d
            for tok in frag.lstrip("/").split("/"):
                if isinstance(cur, list):
                    try:
                        cur = cur[int(tok)]
                    except Exception:
                        return None, False
                elif isinstance(cur, dict):
                    cur = cur.get(tok)
                    if cur is None:
                        return None, False
                else:
                    return None, False
            d = cur
        strs = []
        _collect_json_strings(d, strs)
        return strs, True
    try:
        with open(fp, "r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
    except Exception:
        return None, False
    if frag and ":" in frag:
        try:
            ln = int(frag.rsplit(":", 1)[1])
            lines = lines[max(0, ln - 60): ln + 60]
        except Exception:
            pass
    return lines, True


def validate_buff_file(path):
    """校验一个登记表文件 → (errors, warnings)。"""
    errs, warns = [], []
    try:
        d = load_json(path)
    except Exception as ex:
        return ["JSON 解析失败：%s" % ex], []
    if d.get("schema_version") != "kt-buff/1":
        errs.append("schema_version 应为 kt-buff/1，实际 %r" % d.get("schema_version"))
    if not d.get("team") and not d.get("scope"):
        errs.append("缺 team 或 scope")
    entries = d.get("entries")
    if not isinstance(entries, list):
        errs.append("缺 entries 数组")
        entries = []
    sc = d.get("shoot_count")
    if d.get("team") and sc is not None and \
            (not isinstance(sc, dict) or "n" not in sc):
        errs.append("shoot_count 格式应为 {n, applies, text_en, anchor, note}")
    elif isinstance(sc, dict) and sc.get("applies") is not None:
        bad = [k for k in sc["applies"]
               if k not in ("operative", "keywords_any", "weapon_kind",
                            "weapon_name_any", "weapon_rule_any")]
        if bad:
            errs.append("shoot_count.applies 键越词表 %r" % bad)
    if isinstance(sc, dict):
        for p_ in sc.get("when") or []:
            if isinstance(p_, dict) and p_.get("k") not in WHEN_KINDS:
                errs.append("shoot_count.when.k 越词表 %r" % p_.get("k"))
        wa_ = sc.get("weapon_applies")
        if wa_ is not None:
            if not isinstance(wa_, dict):
                errs.append("shoot_count.weapon_applies 应为对象")
            else:
                bad_wa = [k for k in wa_
                          if k not in ("weapon_kind", "weapon_name_any",
                                       "weapon_name_none", "weapon_rule_any",
                                       "weapon_source")]
                if bad_wa:
                    errs.append("shoot_count.weapon_applies 含非武器键 %r" % bad_wa)
    ov = d.get("shoot_count_overrides")
    if ov is not None:
        if not isinstance(ov, list):
            errs.append("shoot_count_overrides 应为列表")
        else:
            for i, o in enumerate(ov):
                if not isinstance(o, dict) or "n" not in o or "applies" not in o:
                    errs.append("shoot_count_overrides[%d] 应含 n 与 applies" % i)
                else:
                    for p_ in o.get("when") or []:
                        if isinstance(p_, dict) and p_.get("k") not in WHEN_KINDS:
                            errs.append("shoot_count_overrides[%d].when.k 越词表 %r"
                                        % (i, p_.get("k")))
                    wa_ = o.get("weapon_applies")
                    if wa_ is not None:
                        if not isinstance(wa_, dict):
                            errs.append("shoot_count_overrides[%d].weapon_applies 应为对象"
                                        % i)
                        else:
                            bad_wa = [k for k in wa_
                                      if k not in ("weapon_kind", "weapon_name_any",
                                                   "weapon_name_none",
                                                   "weapon_rule_any", "weapon_source")]
                            if bad_wa:
                                errs.append("shoot_count_overrides[%d].weapon_applies "
                                            "含非武器键 %r" % (i, bad_wa))
                if isinstance(o.get("applies"), dict):
                    bad = [k for k in o["applies"]
                           if k not in ("operative", "keywords_any", "weapon_kind",
                                        "weapon_name_any", "weapon_rule_any")]
                    if bad:
                        errs.append("shoot_count_overrides[%d].applies 键越词表 %r"
                                    % (i, bad))
    for e in entries:
        eid = e.get("id") or "<无 id>"
        src = e.get("source") or {}
        if not src:
            errs.append("%s：缺 source" % eid)
        else:
            if src.get("type") not in SOURCE_TYPES:
                errs.append("%s：source.type 越词表 %r" % (eid, src.get("type")))
            if not src.get("name_en"):
                errs.append("%s：source.name_en 缺失" % eid)
            if not src.get("anchor"):
                warns.append("%s：source.anchor 缺失（无法核对原文）" % eid)
        if not e.get("text_en"):
            errs.append("%s：缺 text_en（原文即数据）" % eid)
        elif src.get("anchor") and not str(src.get("anchor")).startswith("fixture://"):
            t, found = _resolve_anchor(src.get("anchor"))
            if not found:
                warns.append("%s：anchor 指向的文件找不到，未核对逐字原文" % eid)
            elif t is not None:
                want = _norm_text(e["text_en"])
                have = _norm_text(" ".join(str(x) for x in t))
                if want not in have:
                    errs.append("%s：text_en 无法在出处逐字找到（空白/引号已归一）" % eid)
        if e.get("side") not in SIDES:
            errs.append("%s：side 应为 attacker|defender" % eid)
        if e.get("affects") not in AFFECTS:
            errs.append("%s：affects 越词表 %r" % (eid, e.get("affects")))
        ap = e.get("applies")
        if not isinstance(ap, dict):
            errs.append("%s：缺 applies" % eid)
        else:
            for k in ap:
                if k not in ("operative", "keywords_any", "weapon_kind",
                             "weapon_name_any", "weapon_name_none",
                             "weapon_rule_any", "weapon_source"):
                    errs.append("%s：applies 键越词表 %r" % (eid, k))
            ws_ = ap.get("weapon_source")
            if ws_ is not None and ws_ not in ("datacard", "universal"):
                errs.append("%s：applies.weapon_source 应为 datacard|universal" % eid)
            if e.get("side") == "defender" and \
                    (ap.get("weapon_name_any") or ap.get("weapon_rule_any")):
                warns.append("%s：守方条目 weapon_* 应为 null" % eid)
        when = e.get("when")
        if not isinstance(when, list):
            errs.append("%s：缺 when（无条件写 []）" % eid)
            when = []
        for p in when:
            k = p.get("k")
            if k not in WHEN_KINDS:
                errs.append("%s：when.k 越词表 %r" % (eid, k))
            if k == "flag":
                nm = p.get("name") or ""
                if nm not in STD_FLAGS and not p.get("prompt"):
                    errs.append("%s：自定 flag %r 缺 prompt" % (eid, nm))
            if k == "custom" and not p.get("prompt"):
                errs.append("%s：custom 缺 prompt" % eid)
        eff = e.get("effect")
        variants = e.get("variants") or []
        for va in variants:
            if not isinstance(va, dict) or not isinstance(va.get("when"), list):
                errs.append("%s：variants 项应为 {when, effect, note}" % eid)
        if e.get("affects") == "shooting" and not eff and \
                not any(isinstance(va, dict) and va.get("effect") for va in variants):
            errs.append("%s：affects=shooting 但 effect 与变体 effect 全空" % eid)
        if variants and eff and not e.get("base_fallback"):
            errs.append("%s：variants 与非空基 effect 并存，需显式 \"base_fallback\": true "
                        "确认\"变体皆不真→回退基效果\"语义（56）" % eid)
        side = e.get("side")
        for src_eff in ([eff] if eff else []) + \
                [va.get("effect") or {} for va in variants if isinstance(va, dict)]:
            if not src_eff:
                continue
            vocab = EFFECT_KEYS_ATK if side == "attacker" else EFFECT_KEYS_DEF
            for k in src_eff:
                if k not in vocab:
                    errs.append("%s：effect 键越词表 %r（side=%s）" % (eid, k, side))
            for it in src_eff.get("add_rules") or []:
                nm = it if isinstance(it, str) else (it or {}).get("rule")
                if nm and nm.lower() not in RULE_BOOL and nm.lower() not in RULE_NUM \
                        and nm.lower() not in RULE_LIST_ONLY:
                    errs.append("%s：add_rules 值越词表 %r" % (eid, nm))
                elif nm and nm.lower() in RULE_LIST_ONLY:
                    warns.append("%s：add_rules 含只列不算的效果 %r（SCHEMA 应写 notes）"
                                 % (eid, nm))
            for r in src_eff.get("dmg_reduce") or []:
                if not isinstance(r, dict) or \
                        not {"when", "min_dmg", "amount", "scope"} <= set(r):
                    errs.append("%s：dmg_reduce 项缺字段 %r" % (eid, r))
        if e.get("tier") not in TIERS_SET:
            errs.append("%s：tier 应为 T0~T4" % eid)
        c = e.get("cost")
        if not isinstance(c, dict) or "cp" not in c or "ap" not in c or "limit" not in c:
            errs.append("%s：cost 应含 cp/ap/limit" % eid)
        dur = e.get("duration")
        if dur is not None and dur not in ("action", "activation",
                                           "turning_point", "battle"):
            errs.append("%s：duration 越词表 %r（action/activation/turning_point/battle）"
                        % (eid, dur))
        ch = e.get("choice")
        if ch is not None and (not isinstance(ch, dict) or
                               not ch.get("name") or not ch.get("prompt")):
            errs.append("%s：choice 应含 group/name/prompt" % eid)
        # 条目级 when 与变体 when 共用开关名 → 提醒（共同前提 vs 变体条件分层）
        def _flag_names(preds):
            out = set()
            for p_ in preds or []:
                if isinstance(p_, dict) and p_.get("k") in ("flag", "custom", "resource"):
                    out.add(p_.get("name") or p_.get("k"))
            return out
        ew = _flag_names(when)
        overlap = set()
        for va in variants:
            if isinstance(va, dict):
                overlap |= ew & _flag_names(va.get("when"))
        if overlap:
            warns.append("%s：条目级 when 与变体 when 共用开关 %s——确认共同前提与"
                         "变体条件的分层是否是有意的" % (eid, "、".join(sorted(overlap))))
        if not e.get("timing"):
            errs.append("%s：缺 timing（一句中文触发时点）" % eid)
        for field in ("timing", "notes"):
            for w in BANNED_ZH:
                if w in (e.get(field) or ""):
                    errs.append("%s：%s 含禁用词「%s」" % (eid, field, w))
        if isinstance(c, dict):
            for w in BANNED_ZH:
                if w in (c.get("limit") or ""):
                    errs.append("%s：cost.limit 含禁用词「%s」" % (eid, w))
        for w in BANNED_ZH:
            if w in (src.get("name_zh") or ""):
                errs.append("%s：source.name_zh 含禁用词「%s」" % (eid, w))
    return errs, warns


def validate_all(extra=()):
    """校验 kt_buffs/*.json 与 _fixtures 顶层夹具（negative/ 不在扫描内，仅供自检）。"""
    paths = sorted(glob.glob(os.path.join(KT_BUFFS_DIR, "*.json")))
    paths += sorted(glob.glob(os.path.join(FIXTURES_DIR, "*.json")))
    for e in extra or ():
        paths.append(e)
    all_err, all_warn, ids = [], [], {}
    for p in paths:
        rel = os.path.relpath(p, KT_BUFFS_DIR)
        try:
            d = load_json(p)
            for e in d.get("entries") or []:
                i = e.get("id")
                if i:
                    if i in ids:
                        all_err.append((rel, "id 全库重复：%s（先见于 %s）" % (i, ids[i])))
                    ids[i] = rel
        except Exception as ex:
            all_err.append((rel, "JSON 解析失败：%s" % ex))
            continue
        errs, warns = validate_buff_file(p)
        all_err += [(rel, m) for m in errs]
        all_warn += [(rel, m) for m in warns]
    return all_err, all_warn


# ==========================================================================
# 主流程
# ==========================================================================

def check_withdrawn(op, role):
    """已撤卡特工（57）：数据集 operative 级 "withdrawn": true → 拒绝计算并提示。
    可带 "withdrawn_note" 说明原因。兼容 kt-override/1 覆盖层的字符串值：
    布尔 True 与字符串 "true"/"1" 算已撤卡；"false"/""/None 不算。"""
    w = op.get("withdrawn")
    hit = w is True or (isinstance(w, str) and
                        w.strip().lower() in ("true", "1", "yes", "是"))
    if hit:
        note = op.get("withdrawn_note") or "官方本版无该特工数据卡（已撤卡）"
        raise CalcError("%s 特工 %s 已撤卡，拒绝计算：%s"
                        % (role, op.get("id") or "?", note))


def resolve_context(ctx, resolv):
    if not ctx.atk_q:
        raise CalcError("缺 --atk（攻方 队:特工，如 kas:gunner）")
    if not ctx.def_q:
        raise CalcError("缺 --def（守方 队:特工）")
    if ":" not in ctx.atk_q:
        raise CalcError("--atk 应为 队:特工（如 kas:gunner）")
    if ":" not in ctx.def_q and not ctx.all_targets:
        raise CalcError("--def 应为 队:特工（--all-targets 时可只给队名）")
    t, o = ctx.atk_q.split(":", 1)
    aslug = resolv.resolve_team(t)
    ateam = load_team(aslug)
    aop = resolv.resolve_op(ateam, o)
    t, o = (ctx.def_q.split(":", 1) + [None])[:2] if ":" in ctx.def_q \
        else (ctx.def_q, None)
    dslug = resolv.resolve_team(t)
    dteam = load_team(dslug)
    dop = resolv.resolve_op(dteam, o) if o else dteam["operatives"][0]
    ctx.atk_team, ctx.def_team = (aslug, ateam), (dslug, dteam)
    ctx.atk_op, ctx.def_op = aop, dop
    check_withdrawn(aop, "--atk")
    if o and not ctx.all_targets:
        check_withdrawn(dop, "--def")  # --all-targets 逐行算，撤卡行由行级跳过提示
    if ctx.wpn_q:
        ctx.weapon = resolv.resolve_weapon(aop, ctx.wpn_q)
    else:
        ws = [w for w in aop.get("weapons", []) if w.get("kind") == "ranged"]
        if len(ws) == 1:
            ctx.weapon = ws[0]
        elif not ws:
            raise CalcError("该特工没有远程武器")
        else:
            raise CalcError("该特工有多把远程武器，请用 --wpn 指定（序号=名称）：" +
                            "；".join("%d=%s" % (i + 1, w["name"]["en"])
                                      for i, w in enumerate(ws)))
    return ctx


def cmd_run(a):
    resolv = Resolver.build()
    ctx = Ctx(a)
    resolve_context(ctx, resolv)
    files = load_buffs(ctx.killzone, ctx.buffs_extra,
                       atk_slug=ctx.atk_team[0], def_slug=ctx.def_team[0])
    old = None
    if ctx.legacy:
        spec = importlib.util.spec_from_file_location("_kt_old_for_calc", OLD_ENGINE_PATH)
        old = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(old)
    if a.all_targets:
        print(render_all_targets(ctx, files, old))
        return 0
    res = compute_table(ctx, files, old)
    if a.json_out:
        print(json.dumps(result_json(ctx, res, files), ensure_ascii=False, indent=1))
    else:
        print(render_table(ctx, res, files, quote=a.quote))
    return 0


def cmd_validate(a):
    errs, warns = validate_all(a.buffs_extra)
    for f, m in errs:
        print("错误 [%s] %s" % (f, m))
    for f, m in warns:
        print("警告 [%s] %s" % (f, m))
    print("校验完成：错误 %d，警告 %d。" % (len(errs), len(warns)))
    return 1 if errs else 0


def build_arg_parser():
    ap = argparse.ArgumentParser(
        description="杀戮小队射击计算：自动匹配强化，分档出表（引擎 %s）" % ENGINE_VERSION)
    ap.add_argument("--atk", help="攻方 队:特工，如 kas:gunner")
    ap.add_argument("--wpn", help="武器短名或序号（特工远程武器 1 基序号）")
    ap.add_argument("--def", dest="def_", help="守方 队:特工")
    ap.add_argument("--order", choices=("engage", "conceal"), help="目标的命令")
    ap.add_argument("--cover", choices=("none", "light", "heavy"), help="目标掩体")
    ap.add_argument("--obscured", nargs="?", const="true", default=None,
                    help="目标被遮挡（可跟 true/false）")
    ap.add_argument("--range", type=float, help="射击距离（寸）")
    ap.add_argument("--within", type=float, help="目标与射手距离（寸）")
    ap.add_argument("--smoke", nargs="?", const="true", default=None,
                    help="目标完全在烟雾区域内（可跟 true/false）")
    ap.add_argument("--vantage", nargs="?", const="true", default=None,
                    help="射手在制高点（可跟 true/false）")
    ap.add_argument("--lower-by", dest="lower_by", type=float,
                    help="目标比射手低多少寸")
    ap.add_argument("--tokens", help="目标指示物，逗号分隔，如 scanned")
    ap.add_argument("--res", help='资源值 "名=值,..."，如 "command_points=2,hate=0"')
    ap.add_argument("--selected", help="已战前选派的条目 choice.name，逗号分隔")
    ap.add_argument("--flags", help="标准战况开关名，逗号分隔（charged,moved,…）；"
                                    "前缀 ! 表示显式为否（--flags !xxx）")
    ap.add_argument("--tp", type=int, help="当前转折点编号")
    ap.add_argument("--territory", nargs="?", const="true", default=None,
                    help="目标在攻方领土内（可跟 true/false）")
    ap.add_argument("--friendlies",
                    help='友军 "关键词:寸,..."，如 "LEADER:3,any:2"；一段可带多个'
                         '关键词表同一名友军（"ALPHA+VANGUARD:3"），或特工 id；'
                         '是否要求可见按条目原文（多数不要求）')
    ap.add_argument("--killzone", choices=("armageddon", "volkus"), help="当前杀伤区")
    ap.add_argument("--cp", type=int, help="可用 CP")
    ap.add_argument("--double", action="store_true", help="算双射（同武器两枪 volley）")
    ap.add_argument("--chain", help="只算一行：裸面板＋点名的这些攻方强化（条目 id，逗号分隔）")
    ap.add_argument("--no-def-t0", dest="no_def_t0", action="store_true",
                    help="--chain 时不含守方常驻（T0）")
    ap.add_argument("--wounds-left", dest="wounds_left", type=float,
                    help="目标当前剩余耐伤（默认满血）；影响击杀门槛与有效伤")
    ap.add_argument("--share-limited", dest="share_limited", action="store_true",
                    help="把限次条目当作双射两发同享（旧手册读法），行内注明；默认严格读法")
    ap.add_argument("--json", dest="json_out", action="store_true", help="输出结构化 JSON")
    ap.add_argument("--quote", action="store_true", help="表后附每条生效强化英文原文")
    ap.add_argument("--validate", action="store_true", help="校验 kt_buffs/*.json 后退出")
    ap.add_argument("--legacy", action="store_true", help="用旧引擎算同一组参数（仅对照）")
    ap.add_argument("--all-targets", dest="all_targets", action="store_true",
                    help="对守方全队逐个算一行（常驻口径）")
    ap.add_argument("--buffs-extra", action="append", default=[],
                    help="额外登记表文件（测试/夹具用，可重复）")
    ap.add_argument("--selftest", action="store_true", help="运行自检并退出")
    return ap


def _to_bool(a):
    for k in ("obscured", "smoke", "vantage", "territory"):
        v = getattr(a, k)
        if isinstance(v, str):
            setattr(a, k, v.strip().lower() not in ("false", "no", "0", "否"))
    return a


def main(argv=None):
    ap = build_arg_parser()
    a = _to_bool(ap.parse_args(argv))
    if a.selftest:
            return run_selftest()
    if a.validate:
        return cmd_validate(a)
    try:
        return cmd_run(a)
    except CalcError as ex:
        print("错误：%s" % ex, file=sys.stderr)
        return 2


# ==========================================================================
# 自检（--selftest）：夹具驱动，全部通过才退出 0
# ==========================================================================

FIX_ATK = os.path.join(FIXTURES_DIR, "fx_attacker.json")
FIX_DEF = os.path.join(FIXTURES_DIR, "fx_defender.json")
FIX_UNI = os.path.join(FIXTURES_DIR, "fx_universal.json")
FIX_KZ = os.path.join(FIXTURES_DIR, "fx_killzone.json")
FIX_NEG = os.path.join(FIXTURES_DIR, "negative")


def _fixture_ctx(atk="legion-of-the-damned:gunner", wpn="meltagun",
                 dfn="hierotek-circle:chronomancer", **kw):
    # 守方默认取真实数据里 14 血 3+ 的特工，与任务给定的已知数口径一致
    """构造夹具场景上下文（攻方咒缚炮手热熔枪，守方卡舍津军士）。"""
    args = ["--atk", atk, "--wpn", wpn, "--def", dfn]
    for k, v in kw.items():
        flag = "--" + k.replace("_", "-")
        if v is True:
            args.append(flag)
        elif isinstance(v, (list, tuple)):
            for item in v:
                args += [flag, str(item)]
        elif v is not None and v is not False:
            args += [flag, str(v)]
    ns = _to_bool(build_arg_parser().parse_args(args))
    ctx = Ctx(ns)
    resolve_context(ctx, Resolver.build())
    return ctx


def _fx_files(extra=()):
    """自检专用：只读 _fixtures 顶层夹具（不读正式表，不受并行写作影响）。"""
    return load_buffs(extra=list(extra), include_fixtures=True, fixtures_only=True)


def run_selftest():
    import time
    t0 = time.time()
    n_pass = n_fail = n_skip = 0
    skipped_feats = []

    def ok(cond, name):
        nonlocal n_pass, n_fail
        if cond:
            n_pass += 1
        else:
            n_fail += 1
            print("  ✗ %s" % name)

    def skip(name, why):
        nonlocal n_skip
        n_skip += 1
        print("  ⊘ 跳过 %s（%s）" % (name, why))

    files = _fx_files()
    fentries = {}
    for f, e in iter_entries(files):
        fentries[e["id"]] = e
    ok(len(fentries) >= 20, "夹具已装载（>=20 条，实际 %d）" % len(fentries))

    lotd = load_team("legion-of-the-damned")
    kas = load_team("kasrkin")
    _OPTEAM_CACHE["legion-of-the-damned"] = lotd
    _OPTEAM_CACHE["kasrkin"] = kas
    serg = kas["operatives"][0]

    # ---- 1. 谓词求值：真 / 假 / 未知 ----
    ctx = _fixture_ctx()
    ctx.by_id = fentries
    e_cov = fentries["fx:kas-cover-plus"]
    _eff, st, pr = select_effect(e_cov, ctx)
    ok(st == "unknown", "target_in_cover 未提供 → 待确认")
    ok(pr == ["目标是否在掩体中（夹具问句）？"], "谓词自带 prompt 用于提问（增补④）")
    ctx.cover = "light"
    _eff, st, _p = select_effect(e_cov, ctx)
    ok(st == "yes" and eff_effect(e_cov, ctx).get("cover_save_add") == 1,
       "target_in_cover true → 适用")
    ctx.cover = "none"
    _eff, st, _p = select_effect(e_cov, ctx)
    ok(st == "no", "target_in_cover false → 不适用")
    ctx.cover = None
    ctx.tokens = {"scanned"}
    _eff2, st, _p = select_effect(fentries["fx:lotd-scan-target"], ctx)
    ok(st == "yes", "target_token 命中 → 适用")
    ctx.tokens = set()
    _eff2, st, pr = select_effect(fentries["fx:lotd-scan-target"], ctx)
    ok(st == "unknown" and any("指示物" in x for x in pr), "target_token 缺 → 待确认带问句")
    e_kw = fentries["fx:kas-save-leader"]
    ctx_kas = _fixture_ctx(dfn="kasrkin:sergeant")
    ctx_kas.by_id = fentries
    _eff, st, _p = select_effect(e_kw, ctx_kas)
    ok(st == "yes", "target_keyword_any 命中（军士 LEADER）")
    ctx2 = _fixture_ctx(dfn="kasrkin:medic")
    ctx2.by_id = fentries
    ok(not applies_match(e_kw, ctx2.def_op, "kasrkin", None),
       "keywords_any 未命中（医疗兵无 LEADER）→ applies 不通过")
    e_t = fentries["fx:lotd-tp1"]
    _eff, st, _p = select_effect(e_t, ctx)
    ok(st == "unknown", "tp_min 未提供 → 待确认")
    ctx.tp = 3
    _eff, st, _p = select_effect(e_t, ctx)
    ok(st == "yes", "tp_min 满足 → 适用")
    ctx.tp = 0
    _eff, st, _p = select_effect(e_t, ctx)
    ok(st == "no", "tp_min 不满足 → 不适用")
    e_f = fentries["fx:lotd-materal"]
    ctx.tp = None
    _eff, st, _p = select_effect(e_f, ctx)
    ok(st == "unknown", "variants 全部未知 → 待确认")
    ctx.flags = {"materialised"}
    eff, st, _p = select_effect(e_f, ctx)
    ok(st == "yes" and eff.get("add_rules") == ["relentless"], "变体一命中 → 取变体效果")
    ctx.flags = set()
    e_fr = fentries["fx:cmd-reroll"]
    _eff, st, pr_r = select_effect(e_fr, ctx)
    ok(st == "unknown", "resource 未提供 → 待确认")
    ok((pr_r or [""])[0] == "所需资源是否至少 1？" and
       "command_points" not in (pr_r or [""])[0],
       "resource 缺 prompt 时生成中文问句且不暴露内部资源名")
    ctx.res = {"command_points": 0}
    _eff, st, _p = select_effect(e_fr, ctx)
    ok(st == "no", "resource 值不足 min → 不适用（空罐类表达）")
    ctx.res = {"command_points": 2}
    _eff, st, _p = select_effect(e_fr, ctx)
    ok(st == "yes", "resource 值满足 min（--res）→ 适用")
    ctx.res = {}

    # 增补：friendly_within 的 keywords_none（排除带这些关键词的友军）
    e_fn = fentries["fx:lotd-nob-nearby"]
    ctx.friendlies = []
    _eff, st, pr_fn = select_effect(e_fn, ctx)
    ok(st == "unknown" and "不含 GROT" in (pr_fn or [""])[0],
       "friendly_within 未提供 → 待确认，问句带排除说明")
    ctx.friendlies = [(["NOBZ MOB"], 3)]
    _eff, st, _p = select_effect(e_fn, ctx)
    ok(st == "yes", "friendly_within 命中（6 寸内 NOBZ MOB）")
    ctx.friendlies = [(["GROT"], 3)]
    _eff, st, _p = select_effect(e_fn, ctx)
    ok(st == "no", "keywords_none 排除 GROT → 不适用")
    ctx.friendlies = [(["GROT"], 3), (["NOBZ MOB"], 8)]
    _eff, st, _p = select_effect(e_fn, ctx)
    ok(st == "no", "范围内只剩被排除的友军 → 不适用")
    ctx.friendlies = [(["GROT"], 3), (["NOBZ MOB"], 5)]
    _eff, st, _p = select_effect(e_fn, ctx)
    ok(st == "yes", "被排除友军在场但另一友军命中 → 适用")
    ctx.friendlies = []

    # ---- 2. applies 过滤 ----
    ok(applies_match(fentries["fx:lotd-always"], ctx.atk_op, "legion-of-the-damned",
                     ctx.weapon), "weapon_name_any 子串命中 meltagun")
    ok(not applies_match(fentries["fx:lotd-always"], ctx.atk_op,
                         "legion-of-the-damned",
                         {"name": {"en": "Boltgun"}, "kind": "ranged", "rules": []}),
       "weapon_name_any 不命中 boltgun")
    ok(applies_match(fentries["fx:lotd-heavy-strip"],
                     _op_of("legion-of-the-damned", "incinerator"),
                     "legion-of-the-damned",
                     _wpn_of("legion-of-the-damned", "incinerator", 1)),
       "weapon_rule_any 命中 heavy")
    ok(not applies_match(fentries["fx:lotd-heavy-strip"], ctx.atk_op,
                         "legion-of-the-damned", ctx.weapon),
       "weapon_rule_any 不命中（热熔枪无重型）")
    ok(applies_match(fentries["fx:kas-always"], serg, "kasrkin", None),
       "守方条目只看被射击特工")
    ok(applies_match(fentries["fx:kas-save-leader"], serg, "kasrkin", None),
       "keywords_any 命中 LEADER")

    # ---- 3. 叠加规则 ----
    ac = compose_attacker([{"add_rules": [{"rule": "piercing", "x": 1}]},
                           {"add_rules": [{"rule": "piercing", "x": 2}]}])
    ok(ac["pierce"] == 2, "同名穿刺取对攻方更有利的 2")
    ac = compose_attacker([{"add_rules": [{"rule": "lethal", "x": 5}]},
                           {"add_rules": [{"rule": "lethal", "x": 4}]}])
    ok(ac["lethal"] == 4, "同名致命取更小的 4")
    ac = compose_attacker([{"add_rules": [{"rule": "devastating", "x": 1}]},
                           {"add_rules": [{"rule": "devastating", "x": 4}]}])
    ok(ac["dev"] == 4, "同名毁灭取更大的 4")
    ac = compose_attacker([{"add_rules": [{"rule": "accurate", "x": 1}]},
                           {"add_rules": [{"rule": "accurate", "x": 1}]},
                           {"add_rules": [{"rule": "accurate", "x": 1}]}])
    ok(ac["accurate"] == 2, "多条精准按精准 2 封顶")
    ac = compose_attacker([{"reroll_one": 1}, {"reroll_one": 1}])
    ok(ac["reroll_one"] == 2, "多条单骰重投累加")
    ac = compose_attacker([{"add_rules": ["relentless"]},
                           {"add_rules": ["ceaseless"]}])
    ok(ac["relentless"] and ac["ceaseless"], "无情与不懈并存（引擎按无情优先）")
    ac = compose_attacker([{"add_rules": ["torrent", "shock"]},
                           {"crit_d3": "strike"}, {"crit_d3": "retention"}])
    ok(ac["list_only"] == ["洪流（多目标溅射）", "震撼（射击序列中无效果）"],
       "洪流/震撼只列不算")
    ok(len(ac["crit_d3"]) == 2, "致命一击两读法冲突被收集（引擎侧择优）")
    dc = compose_defender([{"save_add": 1}, {"save_add": 2}])
    ok(dc["save_add"] == 2, "守方豁免改善取优不叠加")
    dc = compose_defender([{"cover_improve_choice": "crit_or_extra"}])
    ok(dc["cover_improve"], "掩体豁免二选一被收集")

    # ---- 4. 合成 → 引擎参数（含契约增补的新键） ----
    panel = parse_panel(_wpn_of("legion-of-the-damned", "gunner", 1), serg)
    ok(panel.A == 4 and panel.hit == 3 and panel.dmg_n == 6 and panel.dmg_c == 3
       and panel.save == 4, "面板解析：热熔枪 4 攻 3+ 6/3，军士存档 4+")
    ok(panel.kw.get("dev") == 4 and panel.kw.get("pierce") == 2, "面板规则：毁灭 4 穿刺 2")
    kw0 = dict(panel.base_kwargs())
    kw0.update(scenario_kwargs(_fixture_ctx(cover="none")))
    merge_attacker(kw0, compose_attacker([{"add_rules": [{"rule": "piercing_crits", "x": 1}]}]))
    ok(kw0.get("pierce_crits") == 1, "夹具 T0 攻方条目注入穿暴 1")
    # 增补① promote_crit → 引擎 promote=True
    kwp = merge_attacker(dict(panel.base_kwargs()),
                         compose_attacker([{"promote_crit": True}]))
    ok(kwp.get("promote") is True, "promote_crit → 引擎 promote=True")
    # 增补② counts_as_obscured 与 --obscured 取或
    kwq = merge_defender(dict(panel.base_kwargs(), obscured=False),
                         compose_defender([{"counts_as_obscured": True}]))
    ok(kwq.get("obscured") is True, "counts_as_obscured → obscured=True（用户未给）")
    kwq2 = merge_defender(dict(panel.base_kwargs(), obscured=True),
                          compose_defender([{"counts_as_obscured": True}]))
    ok(kwq2.get("obscured") is True, "counts_as_obscured 与 --obscured 取或")
    # 增补② deny_attacker_rerolls 清零攻方全部重投
    kwd = merge_attacker(dict(panel.base_kwargs()),
                         compose_attacker([{"reroll_one": 1},
                                           {"add_rules": ["ceaseless", "balanced"]},
                                           {"add_rules": ["relentless"]}]))
    kwd = merge_defender(kwd, compose_defender([{"deny_attacker_rerolls": True}]))
    ok(kwd.get("reroll_one") == 0 and not kwd.get("balanced")
       and not kwd.get("relentless") and not kwd.get("ceaseless"),
       "deny_attacker_rerolls 清零 balanced/relentless/ceaseless/reroll_one")
    # 增补② attacker_hit_worsen 命中值加 n
    kwh = merge_defender(dict(panel.base_kwargs()),
                         compose_defender([{"attacker_hit_worsen": 1}]))
    ok(kwh.get("hit") == 4, "attacker_hit_worsen:1 → 命中值 3+ 变 4+")
    # 增补② crit_damage_as_normal（59）：守方取优＝有效暴伤 min(暴伤, 普伤)
    kwc = merge_defender(dict(panel.base_kwargs()),
                         compose_defender([{"crit_damage_as_normal": True}]))
    ok(kwc.get("dmg_c") == 3 and kwc.get("dmg_n") == 6,
       "crit_damage_as_normal 守方取优：熔枪 6/3 暴伤<普伤 → 等同没开（不反向抬高）")
    kw6 = merge_defender(dict(panel.base_kwargs(), dmg_n=3, dmg_c=4),
                         compose_defender([{"crit_damage_as_normal": True}]))
    ok(kw6.get("dmg_c") == 3 and kw6.get("dmg_n") == 3,
       "crit_damage_as_normal：暴伤>普伤（3/4）→ 暴伤取普伤")
    # 增补② ignore_pierce / attacker_pierce_worsen（新）
    kwi = merge_defender(dict(panel.base_kwargs()),
                         compose_defender([{"ignore_pierce": True}]))
    ok(kwi.get("pierce") == 0 and kwi.get("pierce_crits") == 0,
       "ignore_pierce → 穿刺与穿暴归零（饱和照常）")
    kww = merge_defender(dict(panel.base_kwargs()),
                         compose_defender([{"attacker_pierce_worsen": 1}]))
    ok(kww.get("pierce") == 1 and kww.get("pierce_crits") == 0,
       "attacker_pierce_worsen:1 → 穿 2/穿暴 0 各减 1（最低 0）")
    # 增补① weapon_source：universal 武器只匹配 weapon_source=universal 条目
    frag = universal_weapons()[0]
    ok(frag.get("_source") == "universal", "通用装备武器标记 _source=universal")
    ok(applies_match(fentries["fx:uni-frag-dev"], ctx.atk_op,
                     "legion-of-the-damned", frag),
       "weapon_source=universal 命中手雷")
    ok(not applies_match(fentries["fx:uni-frag-dev"], ctx.atk_op,
                         "legion-of-the-damned", ctx.weapon),
       "weapon_source=universal 不命中数据卡武器")
    ok(applies_match(fentries["fx:lotd-promote"], ctx.atk_op,
                     "legion-of-the-damned", frag),
       "weapon_source 不写＝不限，通用武器也吃条目")
    # 增补② remove_rules range → 忽略武器射程（见第 5 节）
    ok("range" in compose_attacker([{"remove_rules": ["range"]}])["removed"],
       "remove_rules:['range'] 进合法性层移除集")

    # ---- 5. 合法性判断 ----
    c3 = _fixture_ctx(order="conceal", cover="light")
    c3.by_id = fentries
    ac0 = compose_attacker([])
    leg, why, _h = legality_check(panel, ac0, c3)
    ok(leg == "blocked" and "隐蔽" in why, "隐蔽+掩体 → 不可选")
    c4 = _fixture_ctx(order="conceal", cover="none")
    leg, _w, _h2 = legality_check(panel, ac0, c4)
    ok(leg == "ok", "隐蔽+无掩体 → 可选")
    c5 = _fixture_ctx(order="conceal", cover="light")
    ac_seek = compose_attacker([{"seek": True}])
    leg, _w, _h3 = legality_check(panel, ac_seek, c5)
    ok(leg == "ok", "索敌（任意地形）→ 可选")
    ac_seekl = compose_attacker([{"seek_light": True}])
    leg, _w, _h4 = legality_check(panel, ac_seekl, c5)
    ok(leg == "ok", "索敌（轻型）+轻型地形 → 可选")
    c6 = _fixture_ctx(order="conceal", cover="heavy")
    leg, _w, _h5 = legality_check(panel, ac_seekl, c6)
    ok(leg == "blocked", "索敌（轻型）+重型地形 → 仍不可选")
    c7 = _fixture_ctx(order="conceal", cover="light", vantage="true", lower_by="2")
    leg, _w, _h6 = legality_check(panel, ac0, c7)
    ok(leg == "ok", "制高点+低 2 寸+轻型 → 可选")
    c8 = _fixture_ctx(order="conceal", cover="light", vantage="true", lower_by="1")
    leg, _w, _h7 = legality_check(panel, ac0, c8)
    ok(leg == "blocked", "制高点+低 1 寸 → 不可选")
    c9 = _fixture_ctx(order="conceal", cover="light", within="2")
    leg, _w, _h8 = legality_check(panel, ac0, c9)
    ok(leg == "ok", "2 寸内 → 可选")
    c10 = _fixture_ctx()
    leg, _w, _h9 = legality_check(panel, ac0, c10)
    ok(leg == "unknown", "命令掩体未知 → 待确认")
    c11 = _fixture_ctx(atk="legion-of-the-damned:incinerator", wpn="2",
                       order="engage", cover="none", flags="moved")
    c11.by_id = fentries
    panel_h2 = parse_panel(c11.weapon, serg)
    ok(panel_h2.heavy, "重喷面板带重型")
    leg, why, _h10 = legality_check(panel_h2, ac0, c11)
    ok(leg == "blocked" and "移动过" in why, "重型+moved → 不可选")
    ac_rm = compose_attacker([{"remove_rules": ["heavy"]}])
    leg, _w, _h11 = legality_check(panel_h2, ac_rm, c11)
    ok(leg == "ok", "去掉重型的条目 → 照常")
    c12 = _fixture_ctx(order="engage", cover="none", range="30")
    c12.by_id = fentries
    ok(panel.range_in == 6, "热熔枪射程 6 寸")
    leg, why, _h12 = legality_check(panel, ac0, c12)
    ok(leg == "blocked" and "射程" in why, "超出射程 → 不可选")
    ac_rng = compose_attacker([{"remove_rules": ["range"]}])
    leg, _w, _h13 = legality_check(panel, ac_rng, c12)
    ok(leg == "ok", "remove_rules:['range'] → 忽略射程")

    # ---- 6. 短 ID 容错 ----
    r = Resolver.build()
    ok(r.resolve_team("kas") == "kasrkin", "队前缀 kas → kasrkin")
    ok(r.resolve_team("KASRKIN") == "kasrkin", "队不分大小写")
    ok(r.resolve_team("damned") == "legion-of-the-damned", "队子串命中")
    ok(r.resolve_op(lotd, "GUNNER").get("site_id") == "legion-of-the-damned:1",
       "特工不分大小写（站点格式 id 亦认）")
    ok(r.resolve_op(lotd, "gu").get("site_id") == "legion-of-the-damned:1", "特工前缀")
    ok(r.resolve_op(lotd, "1").get("site_id") == "legion-of-the-damned:0",
       "特工 1 基序号＝第一个特工")
    ok(r.resolve_op(lotd, "2").get("site_id") == "legion-of-the-damned:1", "特工 2 ＝ 炮手")
    ok(r.resolve_weapon(_op_of("legion-of-the-damned", "gunner"),
                        "melta")["name"]["en"] == "Meltagun", "武器子串命中")
    fragw = r.resolve_weapon(_op_of("legion-of-the-damned", "gunner"), "frag")
    ok("frag" in (fragw["name"]["en"] or "").lower()
       and fragw.get("_source") == "universal", "武器回落通用装备（手雷）")
    try:
        r.resolve_team("kass")
        ok(False, "查不到队应报错")
    except CalcError as ex:
        ok("最接近的 5 个" in str(ex), "报错列出最接近的 5 个 ID")
    try:
        r.resolve_op(lotd, "zzz")
        ok(False, "查不到特工应报错")
    except CalcError as ex:
        ok("最接近的 5 个" in str(ex), "特工报错列出最接近的 5 个")

    # ---- 7. 增补①③ shoot_count_overrides（带 when，未知进待确认按单射） ----
    ctx.tp = 3
    n_gun, _note, _pr, pend_gun, _r1 = shoot_count_for(ctx, files)
    ok(n_gun == 2 and not pend_gun, "override 条件满足 → 炮手 n=2（优先于 shoot_count.n=1）")
    ctx.tp = None
    n_pend, _n2, pr_pend, pend_pend, _r2 = shoot_count_for(ctx, files)
    ok(pend_pend and n_pend == 1 and "夹具问句" in (pr_pend or ""),
       "override 条件未知 → 待确认（按单射并标明）")
    ctx.tp = 0
    n_low, _n3, _pr3, pend_low, _r3 = shoot_count_for(ctx, files)
    ok(n_low == 1 and not pend_low, "override 条件为假 → 回落 shoot_count.n=1")
    ctx.tp = None
    anc = _fixture_ctx(atk="legion-of-the-damned:ancient", wpn="boltgun")
    n_anc, _nn, pr_a, pend_a, _r4 = shoot_count_for(anc, files)
    ok(n_anc == 1 and pend_a and "夹具问句" in (pr_a or ""),
       "override 不命中 → 回落 shoot_count，其 when 未知 → 待确认按 1 次（增补四）")
    anc.tp = 3
    n_a3, _x, _y, pend_a3, _r5 = shoot_count_for(anc, files)
    ok(n_a3 == 2 and not pend_a3, "shoot_count.when 条件满足 → n=2（增补四）")
    anc.tp = 0
    n_a0, _x2, _y2, pend_a0, _r6 = shoot_count_for(anc, files)
    ok(n_a0 == 1 and not pend_a0, "shoot_count.when 条件为假 → n=1（增补四）")

    # ---- 7b. 增补三/四：新效果键 → 引擎参数映射 ----
    kws_ = merge_attacker(dict(panel.base_kwargs()),
                          compose_attacker([{"salvage_fail_on_two_fails": True}]))
    ok(kws_.get("close_assault") is True, "salvage_fail_on_two_fails → close_assault=True")
    ac_dd = compose_attacker([{"deny_defence_rerolls": True}])
    ok(ac_dd.get("deny_def_rerolls") is True, "deny_defence_rerolls 收集")
    vs_dd = expand_kwargs(panel.base_kwargs(), scenario_kwargs(ctx),
                          ac_dd, compose_defender([{"def_reroll": "one"}]))
    ok(vs_dd and all("def_reroll" not in kw for kw, _n in vs_dd),
       "deny_defence_rerolls → 守方重投置空")
    kis_ = merge_defender(dict(panel.base_kwargs(), saturate=True),
                          compose_defender([{"ignore_saturate": True}]))
    ok(kis_.get("saturate") is False, "ignore_saturate → saturate=False")
    kdp_ = merge_defender(dict(panel.base_kwargs()),
                          compose_defender([{"def_promote_crit": True}]))
    ok(kdp_.get("def_promote_crit") is True, "def_promote_crit → 引擎同名参数")
    k1r_ = merge_defender(dict(panel.base_kwargs()),
                          compose_defender([{"def_reroll": "one_result"}]))
    ok(k1r_.get("def_reroll") == "one_result", "def_reroll one_result 传递")
    knr_ = merge_defender(dict(panel.base_kwargs()),
                          compose_defender([{"deny_attacker_reroll_results": [1]}]))
    ok(knr_.get("no_reroll_faces") == (1,), "deny_attacker_reroll_results → no_reroll_faces=(1,)")
    kfs_ = merge_defender(dict(panel.base_kwargs()),
                          compose_defender([{"attacker_sixes_forced_reroll": True}]))
    ok(kfs_.get("force_reroll_crits") is True, "attacker_sixes_forced_reroll → force_reroll_crits=True")
    dch_ = compose_defender([{"dmg_reduce": [{"when": "any", "min_dmg": 3, "amount": 1,
                                              "scope": "each", "chance": "5+"}]}])
    ok(dch_["dmg_reduce"][0].get("chance") == "5+", "dmg_reduce.chance 原样传递")
    kaw_ = merge_defender(dict(panel.base_kwargs()),
                          compose_defender([{"attacker_attack_worsen": 2}]))
    ok(kaw_.get("A") == 2, "attacker_attack_worsen:2 → 攻骰 4 减到 2（最低 1 颗）")
    kaw2_ = merge_defender(dict(panel.base_kwargs()),
                           compose_defender([{"attacker_attack_worsen": 9}]))
    ok(kaw2_.get("A") == 1, "attacker_attack_worsen 超额 → 最低 1 颗")
    kdc_ = merge_defender(dict(panel.base_kwargs()),
                          compose_defender([{"dmg_cap": 3}]))
    ok(kdc_.get("dmg_cap") == 3, "dmg_cap → 引擎同名参数")
    kct_ = merge_defender(dict(panel.base_kwargs()),
                          compose_defender([{"def_crit_threshold": 5}]))
    ok(kct_.get("def_crit_threshold") == 5, "def_crit_threshold → 引擎同名参数")
    kds_ = merge_defender(dict(panel.base_kwargs()),
                          compose_defender([{"def_salvage_fail_on_two_fails": True}]))
    ok(kds_.get("def_salvage") is True, "def_salvage_fail_on_two_fails → def_salvage=True")
    # ignore_injured：程序层核心规则（已重创命中 +1；有 ignore_injured 则不恶化）
    c_inj = _fixture_ctx(flags="injured")
    kinj = apply_injured(dict(panel.base_kwargs()), c_inj, compose_attacker([]))
    ok(kinj.get("hit") == 4, "flags injured → 命中值恶化 1（核心规则，程序层）")
    kinj2 = apply_injured(dict(panel.base_kwargs()), c_inj,
                          compose_attacker([{"ignore_injured": True}]))
    ok(kinj2.get("hit") == 3, "ignore_injured → 已重创也不恶化（增补四）")

    # ---- 8. 复现已知数：裸面板 == 直接调用引擎（1e-12） ----
    c20 = _fixture_ctx(cover="none")
    c20.by_id = fentries
    res = compute_table(c20, files)
    bare = res["rows"][0]
    d_ref = eng.shoot_dist(A=4, hit=3, dmg_n=6, dmg_c=3, save=3, dev=4, pierce=2)
    k_ref, e_ref, _h = eng.volley([d_ref], 14)
    ok(bare["kill"] is not None and abs(bare["kill"] - k_ref) <= TOL,
       "裸面板杀率与 shoot_dist 直接调用一致（1e-12）")
    ok(bare["edmg"] is not None and abs(bare["edmg"] - e_ref) <= TOL,
       "裸面板期望伤与 volley 一致")

    # ---- 9. 手工构造场景：常驻 == 直接调用引擎并手工传参 ----
    c21 = _fixture_ctx(cover="none")
    c21.by_id = fentries
    res21 = compute_table(c21, files)
    resident = res21["rows"][1]
    d_man = eng.shoot_dist(A=4, hit=3, dmg_n=6, dmg_c=3, save=3,
                           dev=4, pierce=2, pierce_crits=1, def_reroll="one")
    k_man, e_man, _h = eng.volley([d_man], 14)
    ok(abs(resident["kill"] - k_man) <= TOL and abs(resident["edmg"] - e_man) <= TOL,
       "常驻行 == 手工传参引擎调用（攻 T0 穿暴 1 + 守 T0 重投一颗）")
    ok(res["rows"][0]["buffs"] == [], "裸面板不带任何强化")
    # 增补② promote_crit / counts_as_obscured 的行值 == 手工传参引擎调用
    rows_promote = [r for r in res21["rows"] if r["buffs"] == ["FX Promote Crit"]]
    d_p = eng.shoot_dist(A=4, hit=3, dmg_n=6, dmg_c=3, save=3, dev=4, pierce=2,
                         pierce_crits=1, def_reroll="one", promote=True)
    ok(rows_promote and abs(rows_promote[0]["kill"] - eng.volley([d_p], 14)[0]) <= TOL,
       "promote_crit 条目行 == 手工传参（promote=True）")
    d_o = eng.shoot_dist(A=4, hit=3, dmg_n=6, dmg_c=3, save=3, dev=4, pierce=2,
                         pierce_crits=1, def_reroll="one", obscured=True)
    rows_obs = [r for r in res21["def_rows"] if r["buffs"] == ["FX Counts Obscured"]]
    ok(rows_obs and abs(rows_obs[0]["kill"] - eng.volley([d_o], 14)[0]) <= TOL,
       "counts_as_obscured 条目行 == 手工传参（obscured=True）")
    # 增补② ignore_pierce / attacker_pierce_worsen 行值 == 手工传参
    d_ip = eng.shoot_dist(A=4, hit=3, dmg_n=6, dmg_c=3, save=3, dev=4,
                          def_reroll="one")
    rows_ip = [r for r in res21["def_rows"] if r["buffs"] == ["FX Ignore Pierce"]]
    ok(rows_ip and abs(rows_ip[0]["kill"] - eng.volley([d_ip], 14)[0]) <= TOL,
       "ignore_pierce 条目行 == 手工传参（穿刺穿暴归零）")
    d_pw = eng.shoot_dist(A=4, hit=3, dmg_n=6, dmg_c=3, save=3, dev=4, pierce=1,
                          def_reroll="one")
    rows_pw = [r for r in res21["def_rows"] if r["buffs"] == ["FX Pierce Worsen"]]
    ok(rows_pw and abs(rows_pw[0]["kill"] - eng.volley([d_pw], 14)[0]) <= TOL,
       "attacker_pierce_worsen 条目行 == 手工传参（穿 2→1）")

    # ---- 10. 待确认分流与「若成立」标注 ----
    ok(any(p["kill"] is not None for p in res21["pending"]), "待确认条目给出若成立数值")
    out = render_table(c21, res21, files)
    ok("假设成立" in out, "输出标注假设成立")
    ok("需要你确认的前提" in out, "待确认单列成组")
    ok("适用但未算" in out, "affects 非 shooting 列入适用但未算")

    # ---- 11. 端到端 CLI（夹具）与 --validate ----
    buf = StringIO()
    _stdout = sys.stdout
    sys.stdout = buf
    try:
        rc = main(["--atk", "lotd:gunner", "--wpn", "meltagun",
                   "--def", "kas:sergeant", "--cover", "none",
                   "--buffs-extra", FIX_ATK, "--buffs-extra", FIX_DEF,
                   "--buffs-extra", FIX_UNI, "--buffs-extra", FIX_KZ])
    finally:
        sys.stdout = _stdout
    ok(rc == 0, "CLI 端到端退出 0")
    cli_out = buf.getvalue()
    ok("裸面板" in cli_out and "常驻" in cli_out, "CLI 输出含裸面板/常驻行")
    ok(("射击次数条件待确认" in cli_out) or ("射击次数按 1 次" in cli_out),
       "射击次数条款未知按单射并标明（或 weapon_applies 限单发并注明原因）")
    ok(all(dw(line) <= 100 for line in cli_out.split("\n")), "输出不超 100 列")
    _stdout2 = sys.stdout
    buf = StringIO()
    sys.stdout = buf
    try:
        rc_v = cmd_validate(argparse.Namespace(buffs_extra=[]))
    finally:
        sys.stdout = _stdout2
    fx_errs = [m for f, m in validate_all([])[0] if f.startswith("_fixtures")]
    ok(not fx_errs, "--validate 对 _fixtures 夹具零错误（正式表错误单独回报）")
    negs = sorted(glob.glob(os.path.join(FIX_NEG, "*.json")))
    ok(len(negs) >= 3, "negative 夹具存在")
    n_bad = sum(1 for p in negs if validate_buff_file(p)[0])
    ok(n_bad == len(negs), "negative 夹具全部被校验判错（不进正式扫描）")
    e_bad = load_json(os.path.join(FIX_NEG, "bad_effect_key.json"))["entries"][0]
    ok(check_effect_keys(e_bad)[0] == ["no_such_key"], "未知效果键被识别")
    try:
        c22 = _fixture_ctx(cover="none")
        c22.by_id = {}
        res22 = compute_table(c22, _fx_files(
            extra=[os.path.join(FIX_NEG, "bad_effect_key.json")]))
        ok(any("越词表" in u["tag"] for u in res22["uncomputed"]),
           "词表以外的键：不崩，进适用但未算")
    except Exception as ex:
        ok(False, "未知效果键不崩（异常 %s）" % ex)

    # ---- 12. 双射与守方择优 ----
    c23 = _fixture_ctx(cover="none", double=True)
    c23.by_id = fentries
    res23 = compute_table(c23, files)
    d_ref2 = eng.shoot_dist(A=4, hit=3, dmg_n=6, dmg_c=3, save=3, dev=4, pierce=2)
    k2, _e2, _h2 = eng.volley([d_ref2, d_ref2], 14)
    ok(abs(res23["rows"][0]["kill"] - k2) <= TOL, "双射裸面板 == volley 两发")
    d_entry = [{"side": "defender", "when": [], "cost": {"limit": "不限"},
                "effect": {"cover_improve_choice": "crit_or_extra"}}]
    dcx = compose_defender([{"cover_improve_choice": "crit_or_extra"}])
    c24 = _fixture_ctx(cover="light")
    c24.by_id = fentries
    c24.hp = 14
    kx, _ex, _raw, note = run_engine(parse_panel(c24.weapon, serg), c24, d_entry,
                                     1, "defender")
    pb = parse_panel(c24.weapon, serg).base_kwargs()
    ka = eng.volley([eng.shoot_dist(**merge_defender(
        dict(pb, **scenario_kwargs(c24)), dcx, cover_improve=(True, False)))], 14)[0]
    kb = eng.volley([eng.shoot_dist(**merge_defender(
        dict(pb, **scenario_kwargs(c24)), dcx, cover_improve=(False, True)))], 14)[0]
    ok(abs(kx - min(ka, kb)) <= TOL, "cover_improve_choice 两种都算取守方更好")
    ok("择优" in note, "择优说明出现在行说明")
    # deny_attacker_rerolls 行值 == 手工传参（攻方无重投）
    d_dn = eng.shoot_dist(A=4, hit=3, dmg_n=6, dmg_c=3, save=3, dev=4, pierce=2,
                          pierce_crits=1, def_reroll="one")
    rows_dn = [r for r in res21["def_rows"] if r["buffs"] == ["FX Deny Rerolls"]]
    ok(rows_dn and abs(rows_dn[0]["kill"] - eng.volley([d_dn], 14)[0]) <= TOL,
       "deny_attacker_rerolls 行 == 手工传参（无重投）")

    # ---- 13. 增补三/四：行值 == 手工传参引擎调用；引擎未支持的参数标跳过 ----
    BASEK = dict(A=4, hit=3, dmg_n=6, dmg_c=3, save=3, dev=4, pierce=2,
                 pierce_crits=1, def_reroll="one")

    def rowkill(buffs_name, rows):
        rr = [r for r in rows if r["buffs"] == [buffs_name]]
        return rr[0]["kill"] if rr else None

    # 不依赖引擎新参数的对拍
    d_sv = eng.shoot_dist(**dict(BASEK, close_assault=True))
    k_sv = rowkill("FX Salvage", res21["rows"])
    ok(k_sv is not None and abs(k_sv - eng.volley([d_sv], 14)[0]) <= TOL,
       "salvage 条目行 == close_assault=True")
    d_dd = eng.shoot_dist(**{k: v for k, v in BASEK.items() if k != "def_reroll"})
    k_dd = rowkill("FX Deny Def Reroll", res21["rows"])
    ok(k_dd is not None and abs(k_dd - eng.volley([d_dd], 14)[0]) <= TOL,
       "deny_defence_rerolls 条目行 == 守方无重投")
    d_aw = eng.shoot_dist(**dict(BASEK, A=3))
    k_aw = rowkill("FX Attack Worsen", res21["def_rows"])
    ok(k_aw is not None and abs(k_aw - eng.volley([d_aw], 14)[0]) <= TOL,
       "attacker_attack_worsen 条目行 == 攻骰 4→3")
    d_ii = dict(BASEK)
    d_ii["hit"] += 1
    rows_ii = [r for r in res21["rows"] if r["buffs"] == ["FX Ignore Injured"]]
    ok(rows_ii and rows_ii[0]["kill"] is not None, "ignore_injured 条目行存在")

    # 依赖引擎新参数的对拍：未支持 → 跳过并记录
    gated = [
        ("FX Def Promote", "def_promote_crit", dict(BASEK, def_promote_crit=True),
         "def_promote_crit 条目行 == 引擎同名参数"),
        ("FX Reroll One Result", "def_reroll_one_result",
         dict(BASEK, def_reroll="one_result"), "one_result 条目行 == 引擎同名取值"),
        ("FX No Reroll Face", "no_reroll_faces",
         dict(BASEK, no_reroll_faces=(1,)), "no_reroll_face 条目行 == no_reroll_faces=(1,)"),
        ("FX Force Rr Six", "force_reroll_crits",
         dict(BASEK, force_reroll_crits=True), "force_rr_six 条目行 == force_reroll_crits=True"),
        ("FX Dmg Cap", "dmg_cap", dict(BASEK, dmg_cap=3), "dmg_cap 条目行 == 引擎同名参数"),
        ("FX Def Crit Threshold", "def_crit_threshold",
         dict(BASEK, def_crit_threshold=5), "def_crit_threshold 条目行 == 引擎同名参数"),
        ("FX Def Salvage", "def_salvage", dict(BASEK, def_salvage=True),
         "def_salvage 条目行 == 引擎 def_salvage=True"),
        ("FX Reduce Chance", "dmg_reduce_chance",
         dict(BASEK, dmg_reduce=({"when": "any", "min_dmg": 3, "amount": 1,
                                  "scope": "each", "chance": "5+"},)),
         "reduce_chance 条目行 == 引擎带概率减伤"),
    ]
    for bname, feat, dkw, msg in gated:
        kx_ = rowkill(bname, res21["def_rows"])
        if kx_ is None:
            kx_ = rowkill(bname, res21["rows"])
        if not engine_supports(feat):
            skipped_feats.append(_FEAT_ZH[feat])
            skip(msg, "kt_engine 尚未支持 %s" % feat)
        else:
            ok(kx_ is not None and abs(kx_ - eng.volley([eng.shoot_dist(**dkw)], 14)[0]) <= TOL,
               msg)

    # ---- 14. 增补五处/三处 + 独立核对项 ----
    # range_gt / range_lt（严格）
    e_far = fentries["fx:lotd-far-shot"]
    e_close = fentries["fx:lotd-close-shot"]
    c_r = _fixture_ctx(range="5")
    c_r.by_id = fentries
    _e2, st, _p = select_effect(e_far, c_r)
    ok(st == "no", "range_gt 8：距离 5 → 不适用（严格大于）")
    _e2, st, _p = select_effect(e_close, c_r)
    ok(st == "yes", "range_lt 6：距离 5 → 适用")
    c_r6 = _fixture_ctx(range="6")
    c_r6.by_id = fentries
    _e2, st, _p = select_effect(e_close, c_r6)
    ok(st == "no", "range_lt 6：距离 6 → 不适用（严格小于不含等号）")
    c_r12 = _fixture_ctx(range="12")
    c_r12.by_id = fentries
    _e2, st, _p = select_effect(e_far, c_r12)
    ok(st == "yes", "range_gt 8：距离 12 → 适用")
    _e2, st, _p = select_effect(e_close, c_r12)
    ok(st == "no", "range_lt 6：距离 12 → 不适用")
    c_rn = _fixture_ctx()
    c_rn.by_id = fentries
    _e2, st, _p = select_effect(e_far, c_rn)
    ok(st == "unknown", "range_gt 未提供射程 → 待确认")

    # weapon_name_none
    ok(applies_match(fentries["fx:lotd-not-plasma"], ctx.atk_op,
                     "legion-of-the-damned", ctx.weapon),
       "weapon_name_none plasma：热熔枪适用")
    ok(not applies_match(fentries["fx:lotd-not-plasma"], ctx.atk_op,
                         "legion-of-the-damned",
                         {"name": {"en": "Plasma gun (standard)"}, "kind": "ranged",
                          "rules": []}),
       "weapon_name_none plasma：等离子枪不适用")

    # weapon_rule_any "x Devastating"：带距离前缀的毁灭
    e_pd = fentries["fx:lotd-prefix-dev"]
    bc = load_team("battleclade")
    _OPTEAM_CACHE["battleclade"] = bc
    erad = [w for o in bc["operatives"] for w in o.get("weapons", [])
            if (w.get("name") or {}).get("en") == "Eradication pistol"]
    ok(erad and applies_match(e_pd, ctx.atk_op, "legion-of-the-damned", erad[0]),
       "x Devastating 命中带距离前缀毁灭（Eradication pistol 1\" Devastating 3）")
    ok(not applies_match(e_pd, ctx.atk_op, "legion-of-the-damned", ctx.weapon),
       "x Devastating 不命中普通毁灭（热熔枪 Devastating 4 无前缀）")
    ok(not applies_match(e_pd, ctx.atk_op, "legion-of-the-damned",
                         {"name": {"en": "Plasma pistol (standard)"}, "kind": "ranged",
                          "rules": ["Piercing 1"]}),
       "x Devastating 不命中无毁灭武器")

    # duration：activation 两发都算；strategy_ploy 默认转折点（两发）；限次默认只算一发
    c_dbl = _fixture_ctx(double=True, cover="none")
    c_dbl.by_id = fentries
    res_d = compute_table(c_dbl, files)
    BASEK2 = dict(A=4, hit=3, dmg_n=6, dmg_c=3, save=3, dev=4, pierce=2,
                  pierce_crits=1, def_reroll="one")
    d_act = eng.shoot_dist(**dict(BASEK2, A=6))
    rows_stim = [r for r in res_d["rows"] if r["buffs"] == ["FX Stim"]]
    ok(rows_stim and abs(rows_stim[0]["kill"] -
                         eng.volley([d_act, d_act], 14)[0]) <= TOL,
       "duration=activation 双射两发都算")
    d_ploy = eng.shoot_dist(**dict(BASEK2, A=5))
    rows_ploy = [r for r in res_d["rows"] if r["buffs"] == ["FX Ploy Limited"]]
    ok(rows_ploy and abs(rows_ploy[0]["kill"] -
                         eng.volley([d_ploy, d_ploy], 14)[0]) <= TOL,
       "strategy_ploy 未填 duration 默认转折点 → 两发都算")
    rows_prom = [r for r in res_d["rows"] if r["buffs"] == ["FX Promote Crit"]]
    d_p1 = eng.shoot_dist(**dict(BASEK2, promote=True))
    d_p0 = eng.shoot_dist(**dict(BASEK2))
    best_p = max(eng.volley([d_p1, d_p0], 14)[0], eng.volley([d_p0, d_p1], 14)[0])
    ok(rows_prom and abs(rows_prom[0]["kill"] - best_p) <= TOL,
       "限次条目双射只作用于一发 == 择优放置")
    ok(rows_prom and "只作用于一发" in (rows_prom[0].get("note") or ""),
       "限次条目双射行内注明『只作用于一发』")

    # choice：未点名不进常驻/全部可叠加，点名后正常
    ok(not any("FX Relic Crits" in r["buffs"] for r in res_d["rows"]
               if r["label"] in ("常驻", "全部可叠加")),
       "choice 条目未点名不进常驻/全部可叠加")
    ok(any("FX Relic Crits" in r["buffs"] and r.get("prompts")
           for r in res_d["pending"]),
       "choice 条目未点名进待确认并逐条问 prompt")
    c_sel = _fixture_ctx(double=True, cover="none", selected="fx-relic-crit")
    c_sel.by_id = fentries
    res_sel = compute_table(c_sel, files)
    ok(any("FX Relic Crits" in r["buffs"] for r in res_sel["rows"]),
       "--selected 点名后按正常流程出 T 行")
    d_sel = eng.shoot_dist(**dict(BASEK2, pierce_crits=2))
    rows_sel = [r for r in res_sel["rows"] if r["buffs"] == ["FX Relic Crits"]]
    ok(rows_sel and abs(rows_sel[0]["kill"] - eng.volley([d_sel, d_sel], 14)[0]) <= TOL,
       "点名后的 choice 条目行值正确（限次不限→两发）")

    # setup 列表：逐个显示需先
    row_sl = [r for r in res_d["pending"] if r["buffs"] == ["FX Combo Play"]]
    ok(row_sl and "需先：FX Scan Action" in (row_sl[0]["prereq"] or "")
       and "需先：FX Extra Reroll" in (row_sl[0]["prereq"] or ""),
       "setup 为 id 列表逐个显示需先")

    # counts_as_in_cover：掩体豁免 + 合法性反制 + 不叠加
    dc_c = compose_defender([{"counts_as_in_cover": "light"}])
    kw_c = merge_defender(dict(panel.base_kwargs(), in_cover=False),
                          dc_c)
    ok(kw_c.get("cover_saves") == 1,
       "counts_as_in_cover=light 不在掩体 → 一个掩体豁免（不进引擎参数）")
    kw_c2 = merge_defender(dict(panel.base_kwargs(), in_cover=True),
                           dc_c)
    ok(kw_c2.get("cover_saves") is None or kw_c2.get("cover_saves") == 1,
       "本来在掩体 → 无变化不叠加")
    kw_sat = merge_defender(dict(panel.base_kwargs(), in_cover=False, saturate=True),
                            dc_c)
    ok(kw_sat.get("saturate") is True and kw_sat.get("cover_saves") == 1,
       "饱和时 counts_as_in_cover 仍标 1，由引擎剥光（附录 166-167）")
    rows_cc = [r for r in res_d["def_rows"] if r["buffs"] == ["FX Counts Cover"]]
    ok(rows_cc and rows_cc[0]["kill"] is not None, "counts_as_in_cover 条目行存在")
    # 合法性：隐蔽 + counts_as_in_cover → 不可选；索敌（轻型）→ 可选
    c_cc = _fixture_ctx(order="conceal", cover="none")
    c_cc.by_id = fentries
    dc_cc = compose_defender([{"counts_as_in_cover": "light"}])
    leg_c, _w, _h = legality_check(panel, compose_attacker([]), c_cc, dc_cc)
    ok(leg_c == "blocked", "隐蔽 + counts_as_in_cover(light) → 不可选")
    leg_c2, _w, _h = legality_check(panel, compose_attacker([{"seek_light": True}]),
                                    c_cc, dc_cc)
    ok(leg_c2 == "ok", "索敌（轻型）反制 counts_as_in_cover(light) → 可选")

    # one_crit_as_normal：映射 + 引擎支持时行值对拍
    kw_oc = merge_defender(dict(panel.base_kwargs()),
                           compose_defender([{"one_crit_as_normal": True}]))
    ok(kw_oc.get("crit_as_normal_once") is True, "one_crit_as_normal → 引擎同名参数")
    if engine_supports("crit_as_normal_once"):
        d_oc = eng.shoot_dist(**dict(BASEK2, crit_as_normal_once=True))
        rows_oc = [r for r in res_d["def_rows"]
                   if r["buffs"] == ["FX One Crit Norm"]]
        ok(rows_oc and abs(rows_oc[0]["kill"] -
                           eng.volley([d_oc, d_oc], 14)[0]) <= TOL,
           "one_crit_as_normal 行值 == 引擎同名参数（双射两发都算）")
    else:
        skip("one_crit_as_normal 行值对拍", "kt_engine 尚未支持 crit_as_normal_once")
        skipped_feats.append(_FEAT_ZH.get("crit_as_normal_once", "首暴按普伤"))

    # target_near_attacker_team keywords_any：开关口径 + 问句带关键词
    e_tn = fentries["fx:lotd-team-nearby"]
    _e2, st, pr_tn = select_effect(e_tn, ctx)
    ok(st == "unknown" and "IMPERIUM" in (pr_tn or [""])[0],
       "target_near_attacker_team 未提供 → 待确认，问句带 keywords_any")
    ctx.flags = {"target_near_attacker_team"}
    _e2, st, _p = select_effect(e_tn, ctx)
    ok(st == "yes", "开关口径命中 → 适用（关键词范围由用户保证）")
    ctx.flags = set()

    # ---- 输出可读性：中文名优先 / 标准开关问句表 / 待确认排序 / 队代码 / 合并问句 ----
    ok(entry_label(fentries["fx:lotd-always"]) == "FX 常驻穿暴",
       "条目名称中文优先（①）")
    ok(entry_label_en(fentries["fx:lotd-always"]) == "FX Always-On Crits",
       "英文名保留给 --quote（①）")
    for f_ in list(STD_FLAGS) + ["garrisoning_bunker", "has_searchlight"]:
        q_ = FLAG_PROMPTS.get(f_)
        ok(bool(q_) and not q_.startswith("「"), "标准开关问句表覆盖 %s" % f_)
    ok(_prompt_of({"k": "flag", "name": "moved"}) == FLAG_PROMPTS["moved"],
       "flag 缺 prompt 时用内置中文问句表")
    pr_g = _prompt_of({"k": "resource", "name": "gore_tank_level", "min": 3})
    ok(pr_g == "所需资源是否至少 3？" and "gore_tank_level" not in pr_g,
       "资源谓词生成问句不暴露内部名（③）")
    merged = merge_prompts(["所需资源是否至少 2？", "所需资源是否至少 3？"])
    ok(merged == ["所需资源是否至少 2？（更高要求：3）"],
       "同一资源多个阈值问句合并成一句（③）")
    ok(all("gore_tank_level" not in x for x in merged), "合并后不出现内部名")

    # 待确认按影响排序（④）
    c_srt = _fixture_ctx(cover="none")
    c_srt.by_id = fentries
    res_srt = compute_table(c_srt, files)
    base_k, base_e = res_srt["rows"][1]["kill"], res_srt["rows"][1]["edmg"]
    keys = []
    for r_ in res_srt["pending"]:
        if r_["kill"] is None:
            keys.append(-1.0)
        else:
            keys.append(max(abs(r_["kill"] - base_k),
                            abs(r_["edmg"] - base_e) / max(1.0, res_srt["hp"])))
    ok(keys == sorted(keys, reverse=True), "待确认按对常驻的影响从大到小排序（④）")
    ok(all(r_.get("label") for r_ in res_srt["pending"]), "待确认每条标明档位（④）")
    # 同一条目多个问句合并成一行（渲染后问句在两空格缩进的『问：』行）
    out_srt = render_table(c_srt, res_srt, files)
    q_lines = [ln for ln in out_srt.split("\n") if ln.strip().startswith("问：")]
    ok(all(ln.count("问：") == 1 for ln in q_lines), "同一条目问句合并成一行（④）")

    # 队代码（⑥）：goremonger → gm
    ok(team_code("goremonger") == "gm", "队代码读 kt_data/index.json 的 code（⑥）")
    ok(team_code("kasrkin") == (load_index()["teams"]["kasrkin"]["code"]),
       "队代码与 index 完全一致（有 index 的队不回退自动缩写）")
    c_gm = _fixture_ctx(atk="kas:gunner", wpn="meltagun", dfn="gm:aspirant",
                        cover="none")
    c_gm.by_id = fentries
    files_gm = load_buffs(atk_slug="kasrkin", def_slug="goremonger")
    out_gm = render_table(c_gm, compute_table(c_gm, files_gm), files_gm)
    ok(out_gm.split("\n")[0].startswith("攻方 %s:gunner" % team_code("kasrkin")),
       "表头队代码与 index 一致")
    ok("gore:aspirant" not in out_gm and "gm:aspirant" in out_gm,
       "守方队代码显示 gm 而非 gore（⑥）")

    # 不许截断：任何行不超 100 列；被截断的『生效强化』进各行说明完整给出
    ok(all(dw(ln) <= 100 for ln in out_gm.split("\n")), "新格式输出不超 100 列（②）")
    ok(any("各行说明" in ln for ln in out_gm.split("\n")), "有各行说明段落（②）")

    # 变体：多个同时成立取第一个
    e_vo = fentries["fx:lotd-variant-overlap"]
    c_v1 = _fixture_ctx(flags="on_vantage", lower_by="1")
    c_v1.by_id = fentries
    eff_v, st, _p = select_effect(e_vo, c_v1)
    ok(st == "yes" and eff_v.get("add_rules") == [{"rule": "piercing", "x": 1}],
       "多个变体同时成立取第一个（更具体的排前面）")
    c_v2 = _fixture_ctx(flags="on_vantage")
    c_v2.by_id = fentries
    eff_v2, st, _p = select_effect(e_vo, c_v2)
    ok(st == "unknown",
       "第一变体未知 → 整条待确认（不静默取其后的变体；select_effect 修复后语义）")
    c_v3 = _fixture_ctx(flags="on_vantage", lower_by="0")
    c_v3.by_id = fentries
    eff_v3, st, _p = select_effect(e_vo, c_v3)
    ok(st == "yes" and eff_v3.get("add_rules") == ["relentless"],
       "第一变体条件为假时取第二个（修复后仍成立）")

    # validate：变体重叠提醒 + duration/choice/weapon_applies 词表检查
    warns_att = validate_buff_file(FIX_ATK)[1]
    ok(any("共用开关" in w for w in warns_att),
       "条目级 when 与变体 when 共用开关 → validate 提醒")

    # weapon_applies：不满足 → 1 次 + 原因；满足 → 正常
    c_bp = _fixture_ctx(wpn="1", tp="3")
    c_bp.by_id = fentries
    n_bp, _nn2, _pr2, pd_bp, reason_bp = shoot_count_for(c_bp, files)
    ok(n_bp == 1 and not pd_bp and reason_bp and "weapon_applies" in reason_bp,
       "weapon_applies 不满足（爆矢手枪）→ 1 次并注明原因")
    ctx.tp = 3
    n_mg, _nn3, _pr3, pd_mg, reason_mg = shoot_count_for(ctx, files)
    ok(n_mg == 2 and reason_mg is None and not pd_mg,
       "weapon_applies 满足（热熔枪）且 when 满足 → 正常 n=2")
    ctx.tp = None

    # ---- 15. 验收返修：①等值匹配 ②legacy dmg_cap ③--chain ④--wounds-left
    #        ⑤原始期望伤 ⑥--share-limited ⑦输出三处 ----
    # ① 等值匹配：限定单特工的条目不能命中同队其他特工（回归：Brutish 案例）
    gm = load_team("goremonger")
    o5 = [o for o in gm["operatives"] if o.get("site_id") == "goremonger:5"][0]
    others = [o for o in gm["operatives"] if o.get("site_id") != "goremonger:5"]
    ent5 = {"side": "defender",
            "applies": {"operative": ["goremonger:5"], "keywords_any": None,
                        "weapon_kind": "any", "weapon_name_any": None,
                        "weapon_rule_any": None}}
    ok(applies_match(ent5, o5, "goremonger", None),
       "applies.operative 等值命中 goremonger:5 本尊")
    ok(all(not applies_match(ent5, o, "goremonger", None) for o in others),
       "限定单特工的条目不命中同队其他特工（回归 ①）")
    ok(not applies_match({"side": "defender",
                          "applies": {"operative": ["legion-of-the-damned"],
                                       "keywords_any": None, "weapon_kind": "any",
                                       "weapon_name_any": None,
                                       "weapon_rule_any": None}},
                         ctx.atk_op, "legion-of-the-damned", ctx.weapon),
       "裸队名不再是合法特工引用（回归 ①）")

    # ② legacy 缺 dmg_cap → 行内注明
    import importlib.util as _ilu
    spec_old = _ilu.spec_from_file_location("_kt_old_st", OLD_ENGINE_PATH)
    old_mod = _ilu.module_from_spec(spec_old)
    spec_old.loader.exec_module(old_mod)
    c_lg = _fixture_ctx(cover="none")
    c_lg.by_id = fentries
    c_lg.hp = 10
    d_cap_entry = [{"side": "defender", "when": [], "cost": {"limit": "不限"},
                    "effect": {"dmg_cap": 8}}]
    _k2, _e2, _r2, miss2 = run_engine_legacy(parse_panel(ctx.weapon, serg), c_lg,
                                              d_cap_entry, 1, "defender", old_mod)
    ok(any("伤害封顶" in m for m in miss2),
       "legacy 丢弃 dmg_cap 时行内注明『旧引擎不支持：伤害封顶』（②）")

    # ③ --chain：只算 裸面板＋点名条目（+守方常驻；--no-def-t0 关掉）
    c_ch = _fixture_ctx(cover="none", chain="fx:lotd-always,fx:lotd-promote")
    c_ch.by_id = fentries
    res_ch = compute_table(c_ch, files)
    ok(len(res_ch["rows"]) == 2 and res_ch["rows"][0]["label"] == "裸面板"
       and res_ch["rows"][1]["label"] == "链", "--chain 只出 裸面板＋链 两行（③）")
    chain_buffs = res_ch["rows"][1]["buffs"]
    ok("FX 常驻穿暴" in chain_buffs and "FX Promote Crit" in chain_buffs
       and "FX Accurate Alpha" not in chain_buffs,
       "链行只含点名条目（其余强化不进）")
    d_ch = eng.shoot_dist(A=4, hit=3, dmg_n=6, dmg_c=3, save=3, dev=4, pierce=2,
                          pierce_crits=1, def_reroll="one", promote=True)
    ok(abs(res_ch["rows"][1]["kill"] - eng.volley([d_ch], 14)[0]) <= TOL,
       "链行数值 == 裸面板＋点名条目＋守方常驻")
    c_ch0 = _fixture_ctx(cover="none", chain="fx:lotd-always,fx:lotd-promote",
                         no_def_t0=True)
    c_ch0.by_id = fentries
    res_ch0 = compute_table(c_ch0, files)
    d_ch0 = eng.shoot_dist(A=4, hit=3, dmg_n=6, dmg_c=3, save=3, dev=4, pierce=2,
                           pierce_crits=1, promote=True)
    ok(abs(res_ch0["rows"][1]["kill"] - eng.volley([d_ch0], 14)[0]) <= TOL,
       "--no-def-t0 关掉守方常驻")
    try:
        c_bad = _fixture_ctx(cover="none", chain="fx:lotd-no-such")
        c_bad.by_id = {}
        compute_table(c_bad, files)
        ok(False, "--chain 未知 id 应报错")
    except CalcError as ex:
        ok("找不到条目 id" in str(ex), "--chain 未知 id 报错并列出")

    # ④ --wounds-left：击杀门槛与有效伤
    c_w = _fixture_ctx(cover="none", wounds_left="7")
    c_w.by_id = fentries
    res_w = compute_table(c_w, files)
    d_w = eng.shoot_dist(A=4, hit=3, dmg_n=6, dmg_c=3, save=3, dev=4, pierce=2)
    ok(abs(res_w["rows"][0]["kill"] - eng.volley([d_w], 7)[0]) <= TOL,
       "--wounds-left 7 → 击杀门槛 7（④）")
    ok(res_w["rows"][0]["edmg"] <= 7 + 1e-9, "有效伤截断到剩余血量（④）")
    try:
        c_w99 = _fixture_ctx(cover="none", wounds_left="99")
        c_w99.by_id = fentries
        compute_table(c_w99, files)
        ok(False, "--wounds-left 超上限应报错")
    except CalcError as ex:
        ok("wounds-left" in str(ex), "--wounds-left 超上限报错")

    # ⑤ 原始期望伤列：未截断值
    ok(res_w["rows"][0].get("raw_edmg") is not None and
       res_w["rows"][0]["raw_edmg"] >= res_w["rows"][0]["edmg"] - 1e-9,
       "原始期望伤 ≥ 有效伤（④⑤）")
    d_full = eng.shoot_dist(A=4, hit=3, dmg_n=6, dmg_c=3, save=3, dev=4, pierce=2)
    raw_full = sum(x * p for x, p in d_full.items())
    ok(abs(res_w["rows"][0]["raw_edmg"] - raw_full) <= TOL,
       "原始期望伤 == 未截断分布期望（⑤）")

    # ⑥ --share-limited：限次条目双发同享（旧手册读法）
    c_sh = _fixture_ctx(double=True, cover="none", share_limited=True)
    c_sh.by_id = fentries
    res_sh = compute_table(c_sh, files)
    d_sh = eng.shoot_dist(**dict(BASEK2, promote=True))
    rows_sh = [r for r in res_sh["rows"] if r["buffs"] == ["FX Promote Crit"]]
    ok(rows_sh and abs(rows_sh[0]["kill"] - eng.volley([d_sh, d_sh], 14)[0]) <= TOL,
       "--share-limited：限次条目两发同享（⑥）")
    ok(rows_sh and "双发同享读法" in (rows_sh[0].get("note") or ""),
       "行内注明『双发同享读法』（⑥）")
    rows_prom_strict = [r for r in res_d["rows"] if r["buffs"] == ["FX Promote Crit"]]
    ok(rows_prom_strict and abs(rows_prom_strict[0]["kill"] - best_p) <= TOL,
       "默认严格读法：限次条目只作用一发（⑥）")

    # ---- 16. legacy 单发放置对齐 + --wpn 分隔符 ----
    import importlib.util as ilu2
    spec2 = ilu2.spec_from_file_location("_old_st2", OLD_ENGINE_PATH)
    old2 = ilu2.module_from_spec(spec2)
    spec2.loader.exec_module(old2)
    ents_lu = [{"id": "kas:light-em-up", "side": "attacker", "when": [],
                "cost": {"cp": 0, "ap": 0, "limit": "每个转折点一次"},
                "effect": {"add_rules": ["severe"]}},
               {"id": "kas:neutralise-target", "side": "attacker", "when": [],
                "cost": {"cp": 1, "ap": 0, "limit": "每个转折点一次"},
                "effect": {"add_rules": ["relentless"]}}]
    c_lp = _fixture_ctx(atk="kas:trooper", wpn="hot-shot lasgun",
                        dfn="aod:intercessor-warrior", cover="none", range="18",
                        double=True, flags="did_not_move")
    c_lp.hp = 14
    panel_lp = parse_panel(c_lp.weapon, c_lp.def_op)
    _k_ls, _e_ls, _r_ls, _m_ls = run_engine_legacy(panel_lp, c_lp, ents_lu, 2,
                                                   "attacker", old2)
    c_lp.share_limited = True
    _k_sh, _e_sh, _r_sh, _m_sh = run_engine_legacy(panel_lp, c_lp, ents_lu, 2,
                                                   "attacker", old2)
    c_lp.share_limited = False
    ok(_k_ls < _k_sh - 0.05, "legacy 严格明显低于同享（单发放置生效）")
    # strict == 单发增强 + 裸发的两发 volley
    d_boost = old2.shoot_dist(A=4, hit=3, dmg_n=3, dmg_c=4, save=3,
                              severe=True, relentless=True)
    d_plain = old2.shoot_dist(A=4, hit=3, dmg_n=3, dmg_c=4, save=3)
    ok(abs(_k_ls - old2.volley([d_boost, d_plain], 14)[0]) <= TOL,
       "legacy 严格 == 单发增强+裸发（与默认路径同一套场景合成）")
    ok(abs(_k_sh - old2.volley([d_boost, d_boost], 14)[0]) <= TOL,
       "legacy 同享 == 两发同享")
    ok(any("只作用于一发" in m for m in _m_ls), "legacy 严格行注明只作用于一发")
    # --wpn 分隔符混用
    r2 = Resolver.build()
    op_t = _op_of("kasrkin", "trooper")
    for q_ in ("hot-shot_lasgun", "hot_shot_lasgun", "hot-shot lasgun"):
        w_ = r2.resolve_weapon(op_t, q_)
        ok(w_["name"]["en"] == "Hot-shot lasgun", "--wpn 分隔符混用命中（%s）" % q_)

    # ---- 17. 武器面板自带索敌（Seek / Seek Light）的合法性（本轮返修） ----
    p_sl = parse_panel(_wpn_of("wyrmblade", "kelermorph", 0), {"save": "4+"})
    p_sk = parse_panel(_wpn_of("celestian-insidiants", "denuncia", 0), {"save": "4+"})
    ok(p_sl.seek_light and not p_sl.seek, "autostubs 面板带 Seek Light（数据集 rules 基名匹配）")
    ok(p_sk.seek and not p_sk.seek_light, "Voice of condemnation 面板带裸 Seek")
    c_wl = _fixture_ctx(atk="wyrm:kelermorph", wpn="autostubs hypersense",
                        dfn="vsm:marksman", order="conceal", cover="light")
    c_wh = _fixture_ctx(atk="wyrm:kelermorph", wpn="autostubs hypersense",
                        dfn="vsm:marksman", order="conceal", cover="heavy")
    c_we = _fixture_ctx(atk="wyrm:kelermorph", wpn="autostubs hypersense",
                        dfn="vsm:marksman", order="engage", cover="light")
    c_wl.by_id = fentries
    c_wh.by_id = fentries
    ac0w = compose_attacker([])
    leg1, _w1, _h1 = legality_check(p_sl, ac0w, c_wl)
    ok(leg1 == "ok", "① 武器自带 Seek Light：隐蔽+轻掩 → 可选")
    leg2, _w2, _h2 = legality_check(p_sl, ac0w, c_wh)
    ok(leg2 == "blocked", "① 武器自带 Seek Light：隐蔽+重掩 → 仍不可选")
    p_sk2 = parse_panel(_wpn_of("celestian-insidiants", "denuncia", 0), serg)
    leg3, _w3, _h3 = legality_check(p_sk2, ac0w, c_wh)
    ok(leg3 == "ok", "② 武器自带 Seek：隐蔽+重掩 → 可选")
    leg4, _w4, _h4 = legality_check(p_sk2, ac0w, c_wl)
    ok(leg4 == "ok", "② 武器自带 Seek：隐蔽+轻掩 → 可选")
    # ③ 索敌不改变掩体豁免数量：隐蔽+轻掩（可选）与交战+轻掩 的常驻数值逐位一致
    c_wl2 = _fixture_ctx(atk="wyrm:kelermorph", wpn="autostubs hypersense",
                         dfn="vsm:marksman", order="conceal", cover="light")
    c_wl2.by_id = {}
    c_we2 = _fixture_ctx(atk="wyrm:kelermorph", wpn="autostubs hypersense",
                         dfn="vsm:marksman", order="engage", cover="light")
    c_we2.by_id = {}
    res_wl = compute_table(c_wl2, files)
    res_we = compute_table(c_we2, files)
    r1, r0 = res_wl["rows"][1], res_we["rows"][1]
    ok(r1["kill"] is not None and abs(r1["kill"] - r0["kill"]) <= TOL
       and abs(r1["edmg"] - r0["edmg"]) <= TOL,
       "③ 索敌（轻型）可选不剥掩体豁免：常驻数值与交战口径逐位一致")
    kw_probe = dict(p_sk2.base_kwargs())
    kw_probe.update(scenario_kwargs(c_wl))
    ok(kw_probe.get("in_cover") is True and not kw_probe.get("cover_saves")
       and not kw_probe.get("saturate"),
       "索敌不在引擎参数里剥掩体豁免：在掩体 → 默认保留 1 个掩体豁免（③）")

    # ⑦ 输出三处
    # a) 无数值效果的前置动作条目不进数值表
    files_ne = _fx_files(extra=[os.path.join(FIX_NEG, "empty_effect.json")])
    c_ne = _fixture_ctx(cover="none")
    c_ne.by_id = {}
    res_ne = compute_table(c_ne, files_ne)
    ok(any("前置动作" in u["tag"] for u in res_ne["uncomputed"]),
       "无数值效果条目进适用但未算并注明（⑦）")
    ok(not any("FX Empty Action" in r["buffs"] for r in res_ne["rows"]),
       "无数值效果条目不出现在数值表（⑦）")
    # b) 全部可叠加的代价与前提去重
    c_dp = _fixture_ctx(cover="none")
    c_dp.by_id = fentries
    res_dp = compute_table(c_dp, files)
    row_all = [r for r in res_dp["rows"] if r["label"] == "全部可叠加"]
    if row_all and row_all[0]["cost"]:
        parts = row_all[0]["cost"].split("·")
        ok(len(parts) == len(set(parts)), "全部可叠加代价去重（⑦）")
    if row_all and row_all[0]["prereq"]:
        parts = row_all[0]["prereq"].split("；")
        ok(len(parts) == len(set(parts)), "全部可叠加前提去重（⑦）")
    # c) 资源问句：条目有 prompt 就只用 prompt
    merged2 = merge_prompts(["该特工的储罐至少是半满吗？（空罐则本条不适用）",
                             "所需资源是否至少 2？"])
    ok(merged2 == ["该特工的储罐至少是半满吗？（空罐则本条不适用）"],
       "条目有 prompt 时不再出现通用措辞（⑦）")

    # ---- 18. 程序修复批次（2026-12-28，缺口册 1/2/3/4/5/6/7/8/9/10/11/12/13/14/15） ----
    # （1）select_effect 变体短路守卫（P9b 最小修复版）
    e_sg = fentries["fx:lotd-shortcut-guard"]
    c_sg = _fixture_ctx(flags="moved")
    c_sg.by_id = fentries
    _e, st_sg, pr_sg = select_effect(e_sg, c_sg)
    ok(st_sg == "unknown" and pr_sg,
       "修1：条目级 when 未知时变体全真也不得短路（进待确认，前提问句保留）")
    c_sg.res = {"fx_res": 1}
    _e, st_sg2, _pr = select_effect(e_sg, c_sg)
    ok(st_sg2 == "yes", "修1：前提已知＋变体全真 → 正常生效")
    # 真实条目回归：core:vantage-accurate 无 --vantage 时不得静默注入（P9 〇节复现）
    files_real = load_buffs(atk_slug="kasrkin", def_slug="goremonger")
    for _f, e_va in iter_entries(files_real):
        if e_va.get("id") == "core:vantage-accurate":
            c_va = _fixture_ctx(atk="kas:gunner", wpn="meltagun",
                                dfn="gm:aspirant", lower_by="4")
            c_va.by_id = {e["id"]: e for _f2, e in iter_entries(files_real)}
            _e, st_va, pr_va = select_effect(e_va, c_va)
            ok(st_va == "unknown" and any("制高点" in q for q in pr_va),
               "修1：core:vantage-accurate 低4寸≠在制高点（不再静默注入精准 2）")
            break

    # （2）crit_damage_as_normal 守方取优（端到端：熔枪 6/3 行 == 未换伤）
    rows_cn = [r for r in res21["def_rows"] if r["buffs"] == ["FX Crit As Normal"]]
    d_cn = eng.shoot_dist(**BASEK)
    ok(rows_cn and abs(rows_cn[0]["kill"] - eng.volley([d_cn], 14)[0]) <= TOL,
       "修2：crit_damage_as_normal 行（熔枪 6/3）== 未换伤（守方取优等同没开）")

    # （3）dmg_cap 0（端到端：杀率与期望伤为 0）
    c_cap0 = _fixture_ctx(cover="none")
    c_cap0.by_id = fentries
    res_cap0 = compute_table(c_cap0, files)
    rows_cap0 = [r for r in res_cap0["def_rows"] if r["buffs"] == ["FX 不能造伤"]]
    ok(rows_cap0 and rows_cap0[0]["kill"] == 0.0 and
       abs(rows_cap0[0]["edmg"] if rows_cap0[0]["edmg"] is not None
           else 1.0) <= 1e-12,
       "修3：dmg_cap 0 → 杀率/期望伤为 0（不被 falsy 丢弃）")

    # （4）合法性层消费登记 legality 条目
    leg_d = {"deny": ["FX 隐蔽不可选"]}
    leg_l = {"light_cover": ["FX 不借轻型掩体"]}
    leg_u = {"deny_unknown": [("FX Deny Target", "条款是否生效？")]}
    c_lg = _fixture_ctx(order="conceal", cover="light")
    c_lg.by_id = fentries
    st_d, why_d, _h = legality_check(panel, compose_attacker([{"seek_light": True}]),
                                     c_lg, None, leg=leg_d)
    ok(st_d == "blocked" and "FX 隐蔽不可选" in why_d,
       "修4：deny 条款压过索敌（轻型）等豁免（唯 2 寸内例外）")
    st_l, why_l, _h2 = legality_check(panel, compose_attacker([]), c_lg, None,
                                      leg=leg_l)
    ok(st_l == "ok" and "FX 不借轻型掩体" in why_l,
       "修4：不借轻型掩体条款 → 可选并点名条目")
    st_u, why_u, _h3 = legality_check(panel, compose_attacker([]),
                                      _fixture_ctx(order="conceal", cover="none"),
                                      None, leg=leg_u)
    ok(st_u == "unknown" and "FX Deny Target" in why_u,
       "修4：deny 条款未知 → 可选性降为待确认")
    st_2in, _w, _h4 = legality_check(panel, compose_attacker([]),
                                     _fixture_ctx(order="conceal", cover="light",
                                                  within="2"), None, leg=leg_d)
    ok(st_2in == "ok", "修4：deny 条款的 2 寸内例外仍成立")
    # 端到端：deny 夹具（旗标门）+ 不可选理由点名条目；表头说明
    c_lgd = _fixture_ctx(order="conceal", cover="light", flags="fx_deny_active")
    c_lgd.by_id = fentries
    res_lgd = compute_table(c_lgd, files)
    ok(res_lgd["rows"][0]["legality"] == "blocked" and
       "FX 隐蔽不可选" in res_lgd["rows"][0]["legality_why"] and
       any("可选性条款" in ln for ln in render_table(c_lgd, res_lgd, files).split("\n")),
       "修4：端到端 deny 条款使目标不可选，表头与不可选理由点名条目")
    # 端到端：不借轻型掩体 → 可选，且掩体豁免照留（数值 == 交战+轻掩体）
    c_lg3 = _fixture_ctx(order="conceal", cover="light")
    c_lg3.by_id = {}
    res_lg3 = compute_table(c_lg3, files)
    c_lg4 = _fixture_ctx(order="engage", cover="light")
    c_lg4.by_id = {}
    res_lg4 = compute_table(c_lg4, files)
    ok(res_lg3["rows"][1]["legality"] != "blocked" and
       abs(res_lg3["rows"][1]["kill"] - res_lg4["rows"][1]["kill"]) <= TOL and
       abs(res_lg3["rows"][1]["edmg"] - res_lg4["rows"][1]["edmg"]) <= TOL and
       "因〈FX 不借轻型掩体〉可选" in (res_lg3.get("legality_hdr") or ""),
       "修4：端到端不借轻型掩体 → 可选且掩体豁免照留（== 交战+轻掩体）")
    # 消费后不再进"适用但未算"
    ok(not any(u["id"] in ("fx:kas-legality-deny", "fx:kas-legality-light")
               for u in res_lgd["uncomputed"]),
       "修4：已消费的 legality 条目不再列入适用但未算")

    # （5）精准实例计数（附录 121-122）
    ac = compose_attacker([{"add_rules": [{"rule": "accurate", "x": 3}]}])
    ok(ac["accurate"] == 3, "修5：单条精准 3 → 3")
    ac = compose_attacker([{"add_rules": [{"rule": "accurate", "x": 1}]},
                           {"add_rules": [{"rule": "accurate", "x": 1}]}])
    ok(ac["accurate"] == 2, "修5：两条精准 1+1 → 2")
    ac = compose_attacker([{"add_rules": [{"rule": "accurate", "x": 2}]},
                           {"add_rules": [{"rule": "accurate", "x": 3}]}])
    ok(ac["accurate"] == 2, "修5：两条精准 2+3 → 2")
    kw_m = merge_attacker({"accurate": 1},
                          compose_attacker([{"add_rules": [{"rule": "accurate", "x": 1}]}]))
    ok(kw_m["accurate"] == 2, "修5：面板+条目两条实例 → 可按精准 2")
    kw_m2 = merge_attacker({"accurate": 1},
                           compose_attacker([{"add_rules": [{"rule": "accurate", "x": 3}]}]))
    ok(kw_m2["accurate"] == 3, "修5：面板1+条目3 → 保留单条高值（择优）")
    rows_a3 = [r for r in res21["rows"] if r["buffs"] == ["FX 精准3"]]
    d_a3 = eng.shoot_dist(**dict(BASEK, accurate=3))
    d_a2 = eng.shoot_dist(**dict(BASEK, accurate=2))
    ok(rows_a3 and abs(rows_a3[0]["kill"] - eng.volley([d_a3], 14)[0]) <= TOL
       and rows_a3[0]["kill"] > eng.volley([d_a2], 14)[0],
       "修5：单条精准 3 行值 == 精准 3（高于精准 2，不再被钳）")

    # （6）friendly_within：默认不要求可见 / operative / --friendlies 多关键词
    ok(parse_friendlies("ALPHA+VANGUARD:3") == [(["ALPHA", "VANGUARD"], 3.0)],
       "修6：--friendlies 一段多关键词（同一名友军）")
    ok(parse_friendlies("hunter-clade:alpha:3,LEADER:2") ==
       [([ "hunter-clade:alpha"], 3.0), (["LEADER"], 2.0)],
       "修6：--friendlies 支持特工 id 标签")
    e_on = fentries["fx:lotd-op-nearby"]
    c_on = _fixture_ctx()
    c_on.by_id = fentries
    c_on.friendlies = [(["nobz-mob:boss-nob"], 5)]
    _e, st_on, _pr = select_effect(e_on, c_on)
    ok(st_on == "yes", "修6：friendly_within.operative 按特工 id 命中")
    c_on.friendlies = [(["GROT"], 5)]
    _e, st_on2, _pr = select_effect(e_on, c_on)
    ok(st_on2 == "no", "修6：operative 不匹配关键词友军 → 不适用")
    pq = _prompt_of({"k": "friendly_within", "keywords_any": ["LEADER"], "v": 3})
    ok("可见友军" not in pq, "修6：默认不要求可见（生成问句不再写可见友军）")
    pq2 = _prompt_of({"k": "friendly_within", "keywords_any": ["LEADER"], "v": 3,
                      "visible": True})
    ok("可见友军" in pq2, "修6：visible:true → 问句要求可见友军")

    # （7）守方 ignore_injured（与重创不叠加，总恶化恒 1）
    ok("ignore_injured" in EFFECT_KEYS_DEF, "修7：守方词表放行 ignore_injured")
    dc_ns = compose_defender([{"attacker_hit_worsen": 1, "ignore_injured": True}])
    kw_inj0 = apply_injured(dict(panel.base_kwargs()), _fixture_ctx(flags="injured"),
                            compose_attacker([]))
    kwn = merge_defender(kw_inj0, dc_ns, injured_hit=True)
    ok(kwn["hit"] == 4, "修7：守方恶化1+已重创 → 总恶化恒 1（不再双计）")
    kwn0 = merge_defender(dict(panel.base_kwargs()), dc_ns, injured_hit=False)
    ok(kwn0["hit"] == 4, "修7：未重创 → 恶化 1")
    dc_ns2 = compose_defender([{"attacker_hit_worsen": 2, "ignore_injured": True}])
    kwn3 = merge_defender(kw_inj0, dc_ns2, injured_hit=True)
    ok(kwn3["hit"] == 5, "修7：恶化2 与重创不叠加 → 总恶化 2")
    c_ii2 = _fixture_ctx(cover="none", flags="injured")
    c_ii2.by_id = fentries
    res_ii2 = compute_table(c_ii2, files)
    rows_ns = [r for r in res_ii2["def_rows"] if r["buffs"] == ["FX 不与重创叠加"]]
    d_ns = eng.shoot_dist(**dict(BASEK, hit=4))
    ok(rows_ns and abs(rows_ns[0]["kill"] - eng.volley([d_ns], 14)[0]) <= TOL,
       "修7：--flags injured 下守方不叠加条目行 == 总恶化 1")
    # 攻方条目型（conqueror-deprecation 型：hit_improve -1 + ignore_injured）
    c_inj2 = _fixture_ctx(flags="injured")
    kw_cd = apply_injured(dict(panel.base_kwargs()), c_inj2,
                          compose_attacker([{"hit_improve": -1, "ignore_injured": True}]))
    kw_cd = merge_attacker(kw_cd,
                           compose_attacker([{"hit_improve": -1, "ignore_injured": True}]))
    ok(kw_cd.get("hit") == 4, "修7：攻方条目 ignore_injured+恶化1 → 已重创时总恶化 1")

    # （8）--flags !name 显式为否
    pf = _parse_flags("a,!b,c")
    ok(pf == ({"a", "c"}, {"b"}), "修8：--flags !name 解析为显式否集")
    c_fl = _fixture_ctx(flags="!some_cond")
    ok(c_fl.flag("some_cond") is False, "修8：!name → flag() 返回 False")
    st_c = _eval_one("custom", None, {"k": "custom", "name": "some_cond"}, c_fl)
    st_c2 = _eval_one("custom", None, {"k": "custom", "name": "other_cond"}, c_fl)
    ok(st_c == "no" and st_c2 == "unknown", "修8：custom 谓词可答否/未答仍未知")

    # （9）--chain applies 严格 + when 点名即成立 + 未校验条件行
    rs_mis = applies_mismatch_reasons(fentries["fx:lotd-heavy-strip"],
                                      ctx.atk_op, "legion-of-the-damned", ctx.weapon)
    ok(bool(rs_mis) and any("武器规则" in x for x in rs_mis),
       "修9：applies 不匹配逐项给出原因")
    try:
        c_bad_ch = _fixture_ctx(cover="none", chain="fx:lotd-heavy-strip")
        c_bad_ch.by_id = fentries
        compute_table(c_bad_ch, files)
        ok(False, "修9：--chain 武器不匹配应报错")
    except CalcError as ex:
        ok("不适用于当前特工/武器" in str(ex), "修9：--chain applies 不匹配报错并列原因")
    c_ch2 = _fixture_ctx(cover="none", range="5", chain="fx:lotd-far-shot")
    c_ch2.by_id = fentries
    res_ch2 = compute_table(c_ch2, files)
    chain_row2 = res_ch2["rows"][1]
    d_far = eng.shoot_dist(A=4, hit=3, dmg_n=6, dmg_c=3, save=3, dev=4,
                           pierce=2, severe=True, def_reroll="one")
    ok("FX Far Shot" in chain_row2["buffs"] and
       abs(chain_row2["kill"] - eng.volley([d_far], 14)[0]) <= TOL and
       "链行未校验的条件" in (chain_row2.get("note") or ""),
       "修9：when 点名即成立（射程 5 也注入严酷）并输出未校验条件行")

    # （10）Heavy (Dash only) 冲刺例外
    w_dash = {"name": {"en": "Test dash heavy"}, "kind": "ranged",
              "rules": ["Heavy (Dash only)"], "attacks": 2, "hit": "4+",
              "dmg_normal": 1, "dmg_crit": 2, "range_in": 12}
    p_dash = parse_panel(w_dash, serg)
    ok(p_dash.heavy and p_dash.heavy_dash_only, "修10：Heavy (Dash only) 面板识别")
    st_h, _w, _h = legality_check(p_dash, compose_attacker([]),
                                  _fixture_ctx(flags="moved,dashed", order="engage",
                                               cover="none"))
    ok(st_h == "ok", "修10：只冲刺过的移动 → 重型（仅冲刺）仍可用")
    st_h2, why_h2, _h = legality_check(p_dash, compose_attacker([]),
                                       _fixture_ctx(flags="moved", order="engage",
                                                    cover="none"))
    ok(st_h2 == "unknown" and "冲刺" in why_h2, "修10：移动过但冲刺未知 → 待确认")
    st_h3, _w, _h = legality_check(p_dash, compose_attacker([]),
                                   _fixture_ctx(flags="moved,!dashed", order="engage",
                                                cover="none"))
    ok(st_h3 == "blocked", "修10：冲刺以外的移动 → 不可用")
    panel_h3 = parse_panel(_wpn_of("legion-of-the-damned", "incinerator", 1), serg)
    st_h4, _w, _h = legality_check(panel_h3, compose_attacker([]),
                                   _fixture_ctx(flags="moved"))
    ok(panel_h3.heavy and not panel_h3.heavy_dash_only and st_h4 == "blocked",
       "修10：普通重型无冲刺例外（回归）")

    # （11）"只列不算"聚合所有已生效档位
    ok(any("洪流" in x for x in res21["list_only"]),
       "修11：T2 条目的 torrent 列键进只列不算汇总（不只聚 T0）")

    # （12）带星号规则串归一
    ok(_rule_base("Soulstrike *") == "soulstrike" and
       _rule_base("Magnify *") == "magnify" and _rule_base("Blaze*") == "blaze",
       "修12：带星号规则串归一为基名")
    ok(_rule_match("soulstrike", {_rule_base(r) for r in ["Soulstrike *"]}),
       "修12：weapon_rule_any 匹配带星号武器规则")

    # （13）适用但未算显示 CP/AP 代价
    out_uc = render_table(c_cap0, res_cap0, files)
    ok(any(ln.strip().startswith("FX Bayonet Training") and "代价：CP1" in ln
           for ln in out_uc.split("\n")),
       "修13：适用但未算条目打印 CP/AP 代价")

    # （14）withdrawn 已撤卡特工拒算（临时夹具）
    import tempfile
    import shutil as _shutil
    global MERGED_TEAMS_DIR
    tmp_root = os.path.join(HERE, "_scratch")
    tmpdir = tempfile.mkdtemp(prefix="selftest_wd_",
                              dir=tmp_root if os.path.isdir(tmp_root) else None)
    try:
        wteam = {"schema_version": "kt-datacard/1",
                 "name": {"en": "Withdrawn Test Team", "zh": "撤卡测试队"},
                 "provenance": {"fetched": "2026-12-28"},
                 "operatives": [
                     {"ordinal": 0, "id": "wdtest:gone", "site_id": "wdtest:0",
                      "name": {"en": "Gone Operative"}, "keywords": [],
                      "wounds": 8, "save": "4+", "withdrawn": "true",
                      "withdrawn_note": "官方本版无卡（夹具）",
                      "weapons": [{"kind": "ranged", "name": {"en": "Test rifle"},
                                   "attacks": 2, "hit": "4+", "dmg_normal": 1,
                                   "dmg_crit": 2, "range_in": 12}]},
                     {"ordinal": 1, "id": "wdtest:stay", "site_id": "wdtest:1",
                      "name": {"en": "Stay Operative"}, "keywords": [],
                      "wounds": 8, "save": "4+", "withdrawn": "false",
                      "weapons": [{"kind": "ranged", "name": {"en": "Test rifle"},
                                   "attacks": 2, "hit": "4+", "dmg_normal": 1,
                                   "dmg_crit": 2, "range_in": 12}]}]}
        with open(os.path.join(tmpdir, "wdtest.json"), "w", encoding="utf-8") as wf:
            json.dump(wteam, wf, ensure_ascii=False)
        _old_mt = MERGED_TEAMS_DIR
        MERGED_TEAMS_DIR = tmpdir
        try:
            try:
                _fixture_ctx(atk="wdtest:1", wpn="test", dfn="kas:sergeant",
                             cover="none")
                ok(False, "修14：withdrawn 攻方应拒算")
            except CalcError as ex:
                ok("撤卡" in str(ex) and "官方本版无卡" in str(ex),
                   "修14：withdrawn 攻方拒算并提示")
            try:
                _fixture_ctx(atk="kas:gunner", wpn="meltagun", dfn="wdtest:1",
                             cover="none")
                ok(False, "修14：withdrawn 守方应拒算")
            except CalcError as ex:
                ok("撤卡" in str(ex), "修14：withdrawn 守方拒算并提示")
            ctx_wd = _fixture_ctx(atk="wdtest:2", wpn="test", dfn="kas:sergeant",
                                  cover="none")
            ok(ctx_wd.atk_op.get("id") == "wdtest:stay", "修14：未撤卡队友照常计算")
        finally:
            MERGED_TEAMS_DIR = _old_mt
    finally:
        _shutil.rmtree(tmpdir, ignore_errors=True)
    # 真实样本（数据侧已落盘）：hand-of-the-archon 大副 withdrawn="true"（字符串）
    try:
        _fixture_ctx(atk="hota:0", wpn="1", dfn="gm:aspirant", cover="none")
        ok(False, "修14：真实样本 Archsybarite（字符串 \"true\"）应拒算")
    except CalcError as ex:
        ok("撤卡" in str(ex) and "待定" in str(ex),
           "修14：真实样本 withdrawn 字符串值 \"true\" 拒算并带 withdrawn_note")

    # （15）validate：variants＋非空基 effect 需 base_fallback
    e_bf_path = os.path.join(FIX_NEG, "bad_base_fallback.json")
    bf_errs = validate_buff_file(e_bf_path)[0]
    ok(any("base_fallback" in m for m in bf_errs),
       "修15：variants＋非空基 effect 缺 base_fallback → validate 报错")
    ok(not validate_all([])[0], "修15：全库登记表（含 17 条 base_fallback）validate 0 错误")

    print("自检：用例 %d（跳过 %d），通过 %d，失败 %d，耗时 %.1fs"
          % (n_pass + n_fail + n_skip, n_skip, n_pass, n_fail, time.time() - t0))
    if skipped_feats:
        print("跳过原因（引擎尚未支持，已按无处理并在表中注明）：" + "、".join(sorted(set(skipped_feats))))
    return 0 if n_fail == 0 else 1


def _op_of(slug, word):
    t = _OPTEAM_CACHE.get(slug)
    if t is None:
        t = load_team(slug)
        _OPTEAM_CACHE[slug] = t
    for o in t["operatives"]:
        if any(word.lower() == w.lower() for w in op_words(o)):
            return o
    raise CalcError("找不到特工 %s:%s" % (slug, word))


def _wpn_of(slug, word, idx):
    op = _op_of(slug, word)
    ws = [w for w in op.get("weapons", []) if w.get("kind") == "ranged"]
    return ws[idx]


if __name__ == "__main__":
    sys.exit(main())
