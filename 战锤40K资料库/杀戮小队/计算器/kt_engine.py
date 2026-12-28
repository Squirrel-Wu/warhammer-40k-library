#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""杀戮小队射击引擎 v3（KT3 规则口径）——精确分布，纯标准库。

旧引擎 `造伤计算器.py`（上一级目录）一行不改，本引擎经 importlib 按路径加载并复用其
dice_dist / conv / d3_sums / _retain / volley / _discard_one（均为已验收代码）。

与旧引擎的三处口径差异（详见 ENGINE.md）：
  1. 重投互斥：每颗骰整段序列最多重投一次（核心规则 547 行）。重投容量合并建模：
     无情=全部失败骰；不懈=最大计数单一失败面的全部骰；均衡 + reroll_one 各再补 1/r 颗
     单骰重投，且单骰重投只能落在未被无情/不懈触碰的失败骰上。旧引擎的 balance 循环
     允许同一颗骰被重投两次（对拍时新引擎的值才是规则正确的，selftest 第 3 项验证）。
  2. 守方最优格挡：按核心规则 353-358 行对防御骰分配做真枚举（普成挡普击 x、
     两普成合挡暴击 p、暴成挡暴击 z、暴成挡普击 w 四变量全遍历）取守方承伤最小。
     旧引擎固定"暴挡暴→富余暴挡普→普挡普→富余普两两合挡暴"的贪心，在暴伤≠普伤时
     会偏离最优（经穷举验证：只要 dmg_c != dmg_n 就存在偏离组合，不止 dmg_c>2*dmg_n）。
  3. 惩戒/近距离突击的失败骰转化按原文计为"普成"（附录 154-155 行、跳帮者手册）。
     旧引擎把救回的骰移到命中面，当 致命X+ 的 X ≤ 命中值 时该面是暴成面，会错计成暴成。

仅自检用的兼容开关（默认关闭，对外口径一律是新规则）：
  `_greedy_block=True`  沿用旧引擎贪心格挡公式（验证其余管线与旧引擎逐位一致）。
  `_legacy=True`        额外把惩戒/近距离突击的救回骰移到命中面（同上）。
"""
import importlib.util
import os
from collections import defaultdict
from functools import lru_cache

_HERE = os.path.dirname(os.path.abspath(__file__))
_OLD_PATH = os.path.join(os.path.dirname(_HERE), "造伤计算器.py")
_spec = importlib.util.spec_from_file_location("_kt_old_damage_calc", _OLD_PATH)
_old = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_old)

# ---- 复用旧引擎（按任务要求 importlib 加载，不复制重写） ----
dice_dist = _old.dice_dist      # n 颗 D6 的组成分布
conv = _old.conv                # 两个独立分布的卷积
d3_sums = _old.d3_sums          # k 颗 D3 之和的分布（缓存）
volley = _old.volley            # 多射集火 → (杀率, 期望有效伤, 残余血量分布)
_retain = _old._retain          # 骰面组成 → (普成数, 暴成数)
_discard_one = _old._discard_one  # 遮挡弃 1 颗成功（先普后暴；无成功则不变）

# 只读缓存包装：调用方不得修改返回的 dict（本引擎内部也从不修改）
_dice = lru_cache(maxsize=None)(dice_dist)


def _is_fail(f, hit, lethal):
    """面值 f 是否失败骰（1 恒败；≥命中值或暴成面为成功——附录 145-146 致命X+）。"""
    return not (f >= hit or f == 6 or (lethal is not None and f >= lethal))


def _reroll_merged(dist, hit, lethal, relentless, ceaseless, singles, legacy_pool=False):
    """重投合并建模：每颗骰最多重投一次（核心规则 547 行）。

    容量：无情=全部失败骰（附录 160-161）；不懈=失败面中计数最大那一面的全部骰
    （附录 133-134，并列取最低面，与旧引擎一致）；均衡+reroll_one = 再补 s 颗单骰重投，
    只作用于未被无情/不懈触碰的失败骰（重投后的新骰不再重投）。
    被重投的骰换成新的均匀 D6；从哪些失败面取骰不影响下游分布（下游只数成功/失败）。

    legacy_pool（仅自检对拍用）：复刻旧引擎 _balance 的选面口径——命中值以下第一个
    非空骰面（含致命面，旧引擎在 致命X+ < 命中值 时会重投到暴成骰）；default 只取真失败骰。
    """
    out = defaultdict(float)
    for comp, p in dist.items():
        fails = [f for f in range(1, 7) if comp[f - 1] > 0 and _is_fail(f, hit, lethal)]
        t_main, main_face, all_fails = 0, None, False
        if relentless:                      # 无情：全部失败骰
            all_fails = bool(fails)
            t_main = sum(comp[f - 1] for f in fails)
        elif ceaseless and fails:           # 不懈：最大计数失败面（并列取最低面）
            best = max(comp[f - 1] for f in fails)
            main_face = min(f for f in fails if comp[f - 1] == best)
            t_main = comp[main_face - 1]
        kept = list(comp)
        if all_fails:
            for f in fails:                 # 无情：失败骰全部离场换新骰
                kept[f - 1] = 0
            t_single = 0                    # 已无"未被触碰"的失败骰
        else:
            if main_face is not None:
                kept[main_face - 1] -= t_main
            if legacy_pool and main_face is None and not ceaseless:
                pool = [f for f in range(1, hit) if kept[f - 1] > 0]
                t_single = min(singles, sum(kept[f - 1] for f in pool))
                rem = t_single
                for f in pool:
                    take = min(rem, kept[f - 1])
                    kept[f - 1] -= take
                    rem -= take
                    if rem == 0:
                        break
            else:
                untouched = sum(comp[f - 1] for f in fails) - t_main
                t_single = min(singles, untouched)  # 单骰重投只碰未被触碰的失败骰
                rem = t_single
                for f in fails:                     # 剩余失败面从低到高取
                    if f == main_face:
                        continue
                    take = min(rem, kept[f - 1])
                    kept[f - 1] -= take
                    rem -= take
                    if rem == 0:
                        break
        n_rr = t_main + t_single
        if n_rr == 0:
            out[comp] += p
            continue
        kt = tuple(kept)
        for fresh, fp in _dice(n_rr).items():
            out[tuple(a + b for a, b in zip(kt, fresh))] += p * fp
    return dict(out)


def _comp_stage(dist, hit, lethal, punishing, close_assault, obscured, legacy):
    """重投之后的骰面级规则（顺序沿用旧引擎）：惩戒 → 近距离突击 → 遮挡弃成功。

    default：惩戒/近距离突击把失败骰救回为"普成"（附录 154-155：retain one of your
    fails as a NORMAL success；核心 562-563：一颗骰只能被保留一次）——记入附加普成
    计数 B，不落回任何骰面（致命X+ ≤ 命中值时命中面是暴成面，不能移过去）。
    legacy（仅自检对拍）：与旧引擎一致把救回骰移到命中面。
    返回 {(骰面组成, B): 概率}。
    """
    out = defaultdict(float)
    for comp, p in dist.items():
        B = 0
        if punishing:
            _, C = _retain(comp, hit, lethal)
            if C > 0:  # 保留到暴成时，可把一颗失败骰改留普成
                ff = next((f for f in range(1, 7)
                           if comp[f - 1] > 0 and _is_fail(f, hit, lethal)), None)
                if ff is not None:
                    c = list(comp)
                    c[ff - 1] -= 1
                    if legacy:
                        c[hit - 1] += 1   # 旧引擎行为：移到命中面
                    else:
                        B += 1            # 规则口径：计为普成
                    comp = tuple(c)
        if close_assault:
            # 近距离突击第二段（2026-10-16 原文入引擎）："If you roll two or more fails,
            # you can discard one of them to retain another as a normal success instead"
            # = ≥2 失败时净效果 1 颗失败转普成（触发按重投后的当前骰面失败数计）
            if sum(comp[f - 1] for f in range(1, 7) if _is_fail(f, hit, lethal)) >= 2:
                c = list(comp)
                rem = 2
                for f in range(1, 7):
                    if _is_fail(f, hit, lethal) and rem > 0:
                        take = min(rem, c[f - 1])
                        c[f - 1] -= take
                        rem -= take
                if legacy:
                    c[hit - 1] += 1
                else:
                    B += 1
                comp = tuple(c)
        if obscured:
            # 遮挡（核心 337-340，优先于一切）：弃 1 颗自选成功（先普后暴）；
            # 惩戒/近距离突击救回的附加普成也是普成，排在暴成之前弃。
            # 精准直留骰在旧引擎口径下不参与弃骰（见 ENGINE.md 存疑第 1 条）。
            has_norm = any(comp[f - 1] > 0 and f >= hit and f != 6
                           and not (lethal is not None and f >= lethal)
                           for f in range(1, 7))
            if not has_norm and B > 0:
                B -= 1
            else:
                comp = _discard_one(comp, hit, lethal)
        out[(comp, B)] += p
    return dict(out)


_DEF_CACHE = {}


def _def_dist(n, save_eff, def_reroll):
    """n 颗防御骰（含防守重投）→ {(面组成): 概率}。掩体豁免不掷骰、不可重投
    （核心 347 行、554-555 行），另计不在此处。"""
    key = (n, save_eff, def_reroll)
    cached = _DEF_CACHE.get(key)
    if cached is not None:
        return cached
    if def_reroll is None:
        out = _dice(n)
    else:
        out = defaultdict(float)
        for comp, p in _dice(n).items():
            fails = [f for f in range(1, save_eff) if comp[f - 1] > 0]  # 6 恒为成功
            if not fails:
                out[comp] += p
                continue
            if def_reroll == 'one':      # 重投一颗失败防御骰（各失败骰等价，取最低面）
                kept = list(comp)
                kept[fails[0] - 1] -= 1
                for fresh, fp in _dice(1).items():
                    out[tuple(a + b for a, b in zip(kept, fresh))] += p * fp
                continue
            # 'fails'：重投全部失败防御骰
            kept = list(comp)
            total = 0
            for f in fails:
                total += kept[f - 1]
                kept[f - 1] = 0
            for fresh, fp in _dice(total).items():
                out[tuple(a + b for a, b in zip(kept, fresh))] += p * fp
        out = dict(out)
    _DEF_CACHE[key] = out
    return out


def _block_greedy(N, C, nd, K):
    """旧引擎贪心格挡公式（仅 _greedy_block 对拍用）：暴挡暴→富余暴挡普→普挡普→
    富余普两两合挡暴。返回 (被挡普击, 被挡暴击) 的补集即穿透数。"""
    c1 = min(C, K)
    spare = K - c1
    n1 = min(N, nd + spare)
    dleft = nd + spare - n1
    c2 = min(C - c1, dleft // 2)
    return N - n1, C - c1 - c2


def shoot_dist(A, hit, dmg_n, dmg_c, save, *,
               lethal=None, pierce=0, pierce_crits=0, saturate=False, severe=False,
               rending=False, punishing=False, accurate=0, dev=None, crit_d3=None,
               close_assault=False, promote=False, brutal=False,
               balanced=False, relentless=False, ceaseless=False, reroll_one=0,
               dmg_add_n=0, dmg_add_c=0, smoke=False,
               in_cover=False, cover_saves=None, cover_save_crit=False, obscured=False,
               def_reroll=None, save_add=0,
               pierce_only_on_crit=False, ignore_pierce_saturate=False,
               dmg_reduce=(), _greedy_block=False, _legacy=False):
    """一次射击动作的造伤精确分布 {伤害: 概率}（KT3 射击序列，规则出处见 ENGINE.md）。

    A/hit/dmg_n,dmg_c/save：攻击骰数、命中值、普伤/暴伤（面板值）、目标防御值。
    攻方武器规则：lethal=致命X+；pierce=穿X；pierce_crits=穿暴X；saturate=饱和；
      severe=严酷；rending=撕裂；punishing=惩戒；accurate=精准X（直留普成数，旧引擎
      auto_norm）；dev=毁灭X；crit_d3='strike'|'retention'（致命一击两种读法，其他值
      静默无效，同旧引擎）；close_assault=近距离突击；promote=普转暴；brutal=严酷打击
      （守方只能用暴成格挡，附录 130-131）。
    重投（每颗骰整段序列最多一次，核心 547）：relentless=无情；ceaseless=不懈；
      balanced=均衡；reroll_one=r 颗单骰重投（指挥重掷/弹药补给各算 1，核心 662-665）。
    攻方增补：dmg_add_n/dmg_add_c=普/暴伤加值（如跳帮者近距离突击 +1/+1）；smoke=目标
      在烟雾中（穿2→穿1、穿暴2→穿暴1，通用装备 121-124 行）。
    战况与守方：in_cover=目标在掩体；cover_saves=掩体豁免颗数（缺省=在掩体1否则0；
      饱和剥为 0，除非 ignore_pierce_saturate）；cover_save_crit=其中一颗按暴成计；
      obscured=目标被遮挡；def_reroll=None|'one'|'fails'（防守重投，掩体豁免不可重投）；
      save_add=豁免门槛改善值（3→2+ 封顶）；pierce_only_on_crit=守方"普成失去穿刺"
      （仅保留到暴成才计穿刺+穿暴之和）；ignore_pierce_saturate=守方无视穿X与饱和
      （有效穿刺=0 且掩体豁免不被剥）；dmg_reduce=减伤规则元组（见下）。

    dmg_reduce 每项 {"when": "normal"|"crit"|"any", "min_dmg": int, "amount": int,
    "scope": "first"|"each"}：只作用于砍穿攻击骰的伤害（不作用于毁灭直伤与 crit_d3）；
    触发条件看武器面板原始伤害值；"first"=整段序列只减一次（≥1 颗符合的骰砍中才减）；
    "each"=每颗符合的砍穿骰各减一次（每颗减后下限 0）。多项按元组顺序依次结算。

    `_greedy_block` / `_legacy`：仅 selftest 对拍用（见模块 docstring），勿在业务中传。
    """
    if def_reroll not in (None, 'one', 'fails'):
        raise ValueError("def_reroll 必须是 None / 'one' / 'fails'")
    for r in dmg_reduce:
        if (set(r) != {"when", "min_dmg", "amount", "scope"}
                or r["when"] not in ("normal", "crit", "any")
                or r["scope"] not in ("first", "each")):
            raise ValueError("dmg_reduce 项格式非法: %r" % (r,))

    singles = (1 if balanced else 0) + int(reroll_one)
    dist = _dice(A - accurate)                      # 精准X：最多X颗不掷直留普成（附录121-122），
    dist = _reroll_merged(dist, hit, lethal, relentless, ceaseless, singles, _legacy)
    dist = _comp_stage(dist, hit, lethal, punishing, close_assault, obscured, _legacy)
    dn = max(0, dmg_n + dmg_add_n)                  # 每击伤害（下限 0）
    dc = max(0, dmg_c + dmg_add_c)
    save_eff = max(2, save - save_add)              # 豁免门槛改善，最好 2+

    cs = cover_saves if cover_saves is not None else (1 if in_cover else 0)
    if saturate and not ignore_pierce_saturate:     # 饱和剥掩体豁免（附录 166-167）
        cs = 0
    ccrit = 1 if (cover_save_crit and cs > 0) else 0
    cnorm = cs - ccrit

    full = defaultdict(float)
    _bcache = {}
    # 守方格挡目标函数：暴击砍穿的"承伤"含致命一击('strike'读法)的 +D3 期望(+2)——
    # 守方在分配防御骰时能预见该骑乘伤害，故按期望总承伤最小分配
    dc_obj = dc + (2 if crit_d3 == 'strike' else 0)

    def block(N, C, nd, K):
        """返回 (穿透普击, 穿透暴击)。守方最优：x/p/z/w 全枚举取最小承伤
        （核心 353-358：普挡普、两普合挡暴、暴挡普或暴）。"""
        key = (N, C, nd, K)
        hit_ = _bcache.get(key)
        if hit_ is not None:
            return hit_
        best = None
        if brutal:   # 附录 130-131：守方只能用暴成格挡
            for z in range(min(K, C) + 1):
                w = min(K - z, N)
                d = (C - z) * dc_obj + (N - w) * dn
                if best is None or d < best[0]:
                    best = (d, N - w, C - z)
        else:
            for x in range(min(N, nd) + 1):         # 多少防御普成用于挡普击
                r = nd - x
                for pp in range(min(r // 2, C) + 1):   # 其余两颗合挡暴击
                    for z in range(min(K, C - pp) + 1):    # 暴成挡暴击
                        for w in range(min(K - z, N - x) + 1):  # 富余暴成挡普击
                            d = (C - pp - z) * dc_obj + (N - x - w) * dn
                            if best is None or d < best[0]:
                                best = (d, N - x - w, C - pp - z)
        res = (best[1], best[2])
        _bcache[key] = res
        return res

    for (comp, B), p in dist.items():
        N, C = _retain(comp, hit, lethal)
        N += B
        if promote and N > 0:            # 普转暴：无条件一颗（旧引擎同名同义）
            N -= 1
            C += 1
        if rending and C > 0 and N > 0:  # 撕裂：保留暴击时 1 普成按暴成保留
            N -= 1
            C += 1
        if severe and C == 0 and N > 0:  # 严酷：无暴成时 1 普成升暴（触发毁灭/穿暴）
            N -= 1
            C = 1
        if obscured:                     # 遮挡优先于一切：暴成全部按普成保留
            N += C
            C = 0
        p1, pc1 = pierce, pierce_crits
        if smoke:                        # 烟雾（通用装备 121-124）：穿2→穿1、穿暴2→穿暴1
            if p1 == 2:
                p1 = 1
            if pc1 == 2:
                pc1 = 1
        if ignore_pierce_saturate:       # 守方无视穿刺与饱和
            eff = 0
        elif pierce_only_on_crit:        # 守方"普成失去穿刺"：保留到暴成才计穿刺+穿暴
            eff = (p1 + pc1) if C > 0 else 0
        else:                            # 旧引擎口径：穿刺恒计，穿暴仅在有暴成时计
            eff = p1 + (pc1 if C > 0 else 0)
        nd = max(0, 3 - eff)             # 穿X=防御方少收 X 颗（附录 151-152）
        N += accurate                    # 精准直留普成（不掷、不可重投、不参与弃骰）
        if N + C == 0:
            full[0] += p
            continue
        ddist = _def_dist(nd, save_eff, def_reroll)
        for dcomp, dp in ddist.items():
            K = dcomp[5] + ccrit                             # 防御暴成（6）+ 掩体暴成
            nd_t = sum(dcomp[f - 1] for f in range(save_eff, 6)) + cnorm
            if _greedy_block:
                thru_n, thru_c = _block_greedy(N, C, nd_t, K)
            else:
                thru_n, thru_c = block(N, C, nd_t, K)
            strike = thru_n * dn + thru_c * dc
            # 减伤：只作用于砍穿攻击骰伤害；触发看面板原始伤害（dmg_n / dmg_c）
            if dmg_reduce:
                cur_n, cur_c, offset = dn, dc, 0
                for r in dmg_reduce:
                    qn = thru_n if (r["when"] in ("normal", "any") and dmg_n >= r["min_dmg"]) else 0
                    qc = thru_c if (r["when"] in ("crit", "any") and dmg_c >= r["min_dmg"]) else 0
                    if r["scope"] == "each":
                        if qn:
                            cur_n = max(0, cur_n - r["amount"])
                        if qc:
                            cur_c = max(0, cur_c - r["amount"])
                    elif qn + qc > 0:
                        offset -= r["amount"]
                strike = max(0, thru_n * cur_n + thru_c * cur_c + offset)
            # 毁灭X（附录 136-137）：每颗被保留的暴成立即白给 X（被遮挡时 C=0 → 不触发）
            base = strike + (dev or 0) * C
            if crit_d3 == 'retention':
                k = C
            elif crit_d3 == 'strike':
                k = thru_c
            else:
                k = 0
            for extra, p3 in d3_sums(k).items():
                full[base + extra] += p * dp * p3
    return dict(full)


def hot_self_damage(hit):
    """过热（附录 142-143）：用后掷一颗 D6，结果小于命中值 → 该特工受"点数×2"伤。
    返回 {伤害: 概率}（命中值改动影响本骰——核心 566-567 FAQ）。"""
    out = defaultdict(float)
    for r in range(1, 7):
        out[r * 2 if r < hit else 0] += 1.0 / 6.0
    return dict(out)


def shoot_kill(seq, hp):
    """杀率：按结算顺序的单射分布列表 seq 对 hp 血目标的击杀概率。"""
    return volley(seq, hp)[0]
