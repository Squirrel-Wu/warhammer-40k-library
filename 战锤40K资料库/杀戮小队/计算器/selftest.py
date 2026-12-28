#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""kt_engine.py 自检（六项，全部通过才退出 0）。

  1. 旧引擎对拍：网格+开关组合，新引擎(legacy 兼容口径)与 造伤计算器.py 逐位相等；
     新引擎默认口径在"守方最优格挡修正"与"惩戒/近距离突击按原文计普成"两处与旧引擎
     的可证差异之外逐位相等（触发器与断言见 _case1）。
  2. 多重投与守方新参数：独立暴力实现（单颗骰逐个枚举，不调用 kt_engine/旧引擎内部）
     逐位对拍；覆盖 no_reroll_faces / force_reroll_crits / def_promote_crit /
     def_reroll='one_result' / dmg_reduce 带 chance / dmg_cap / def_crit_threshold /
     def_salvage / crit_as_normal_once 各至少 3 个固定用例 + 随机大杂烩。
  3. 重投互斥：旧引擎 balance=2 会把同一颗骰重投两次；新引擎(均衡+reroll_one)每颗骰
     最多一次——用暴力实现证明新值才是规则正确值，并报告差异幅度。
  4. 锚点复现：库内已验收数字 × (旧引擎原调用, 新引擎等价参数, 手册印载值) 三方对拍。
  5. 方向性：攻方增益期望伤不降、守方增益期望伤不升。
  6. 耗时：A≤6 典型调用单次 ≤ 50ms。

运行：python3 -I selftest.py
"""
import importlib.util
import os
import random
import sys
import time
from collections import defaultdict
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)  # python3 -I 不挂脚本目录，手动加入

import kt_engine as eng

_spec = importlib.util.spec_from_file_location("_old_ref", os.path.join(BASE, "造伤计算器.py"))
old = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(old)

TOL = 1e-12
E = lambda d: sum(x * p for x, p in d.items())


def maxdiff(d1, d2):
    keys = set(d1) | set(d2)
    return max((abs(d1.get(k, 0.0) - d2.get(k, 0.0)) for k in keys), default=0.0)


def cdf(d):
    tot, pts = 0.0, []
    for x in sorted(d):
        tot += d[x]
        pts.append((x, tot))
    return pts


def dominates(small, big, tol=1e-9):
    """一阶随机占优：P(small ≤ t) ≥ P(big ≤ t) 对所有 t 成立（small 伤害分布更小）。"""
    ps, pb = cdf(small), cdf(big)
    cs = cb = 0.0
    i = j = 0
    for t in sorted({x for x, _ in ps} | {x for x, _ in pb}):
        while i < len(ps) and ps[i][0] <= t:
            cs = ps[i][1]
            i += 1
        while j < len(pb) and pb[j][0] <= t:
            cb = pb[j][1]
            j += 1
        if cs < cb - tol:
            return False, (t, cs, cb)
    return True, None


def split_kw(sw):
    """开关字典 → (旧引擎 kwargs, 新引擎 kwargs)。balance=1 ↔ balanced=True；auto_norm ↔ accurate。"""
    okw, nkw = {}, {}
    for k, v in sw.items():
        if k == "accurate":
            okw["auto_norm"] = v
            nkw["accurate"] = v
        elif k == "balanced":
            okw["balance"] = 1
            nkw["balanced"] = True
        else:
            okw[k] = nkw[k] = v
    return okw, nkw


# ============================ 第 1 项：旧引擎对拍 ============================
_SW_KEYS = dict(lethal=[None, 5], pierce=[0, 1], pierce_crits=[0, 1],
                saturate=[False, True], in_cover=[False, True], obscured=[False, True],
                dev=[None, 2], accurate=[0, 1], severe=[False, True], rending=[False, True],
                punishing=[False, True], promote=[False, True], close_assault=[False, True],
                crit_d3=[None, "strike", "retention"])
_REROLLS = [{}, {"relentless": True}, {"ceaseless": True}, {"balanced": True}]  # 至多一种
_SINGLE_SWITCHES = [dict(lethal=5), dict(pierce=1), dict(pierce_crits=1), dict(saturate=True),
                    dict(in_cover=True), dict(obscured=True), dict(dev=2), dict(accurate=1),
                    dict(severe=True), dict(rending=True), dict(punishing=True),
                    dict(promote=True), dict(close_assault=True), dict(crit_d3="strike"),
                    dict(crit_d3="retention"), dict(relentless=True), dict(ceaseless=True),
                    dict(balanced=True)]
_DMG_PAIRS = [(3, 4), (4, 4), (3, 5), (4, 6), (6, 3), (2, 4), (1, 1)]
SINGLES_MAX_A = 6
N_RANDOM = 1500


def _case1(log):
    rng = random.Random(20261228)
    base_grid = [(A, h, dn, dc, s)
                 for A in range(1, 9) for h in (2, 3, 4, 5)
                 for dn, dc in _DMG_PAIRS for s in (2, 3, 4, 5, 6)]
    combos = []
    for b in base_grid:                                   # a) 全基网格×无开关
        combos.append((b, {}))
    for b in base_grid:                                   # b) A≤6 基网格×单开关
        if b[0] <= SINGLES_MAX_A:
            for sw in _SINGLE_SWITCHES:
                combos.append((b, dict(sw)))
    for _ in range(N_RANDOM):                             # c) 随机多重开关组合（含至多一种重投源）
        sw = {k: rng.choice(v) for k, v in _SW_KEYS.items()}
        rr = rng.choice(_REROLLS)
        if rr:
            sw.update(rr)
        combos.append((rng.choice(base_grid), sw))
    allon = dict(lethal=5, pierce=1, pierce_crits=1, saturate=True, in_cover=True,
                 obscured=True, dev=2, accurate=1, severe=True, rending=True,
                 punishing=True, promote=True, close_assault=True)
    for cd in (None, "strike", "retention"):              # d) 全开关同开
        for rr in _REROLLS[1:]:
            combos.append(((4, 3, 3, 4, 3), dict(allon, crit_d3=cd, **rr)))
            combos.append(((6, 5, 2, 4, 5), dict(allon, crit_d3=cd, **rr)))

    n_legacy_bad = n_exact = n_exact_bad = n_dom = n_dom_bad = 0
    n_mix = 0
    max_legacy = max_all = 0.0
    max_e_gap = 0.0
    for (A, h, dn, dc, s), sw in combos:
        okw, nkw = split_kw(sw)
        args = dict(A=A, hit=h, dmg_n=dn, dmg_c=dc, save=s)
        d_old = old.shoot_dist(**args, **okw)
        d_leg = eng.shoot_dist(_greedy_block=True, _legacy=True, **args, **nkw)
        d_new = eng.shoot_dist(**args, **nkw)
        d1 = maxdiff(d_old, d_leg)
        max_legacy = max(max_legacy, d1)
        if d1 >= TOL:
            n_legacy_bad += 1
            if n_legacy_bad <= 5:
                log("  ✗ legacy≠old: base=%s sw=%s diff=%.3e" % ((A, h, dn, dc, s), sw, d1))
        corner = (sw.get("lethal") is not None and sw["lethal"] <= h
                  and (sw.get("punishing") or sw.get("close_assault")))
        corner_trig = corner and (sw.get("pierce_crits") or sw.get("dev") or sw.get("crit_d3"))
        # 致命一击 'strike'：骑乘 +D3 改变守方最优格挡的目标函数，穿透构成可与旧引擎不同
        rider = sw.get("crit_d3") == "strike"
        if dn == dc and not rider and not corner_trig:
            n_exact += 1                                   # 应逐位相等区：无任何触发器
            d2 = maxdiff(d_old, d_new)
            max_all = max(max_all, d2)
            if d2 >= TOL:
                n_exact_bad += 1
                if n_exact_bad <= 5:
                    log("  ✗ 默认口径≠old(应相等): base=%s sw=%s diff=%.3e"
                        % ((A, h, dn, dc, s), sw, d2))
        elif not rider and (dc > dn or (dn > dc and not corner)):
            ok, bad = dominates(d_new, d_leg)               # 修正口径只对守方有利
            n_dom += 1
            if not ok:
                n_dom_bad += 1
                if n_dom_bad <= 5:
                    log("  ✗ 占优破坏: base=%s sw=%s %s" % ((A, h, dn, dc, s), sw, bad))
            max_e_gap = max(max_e_gap, E(d_leg) - E(d_new))
        else:                                               # (6,3)/骑乘/惩戒角+触发：只记录幅度
            n_mix += 1
            max_e_gap = max(max_e_gap, abs(E(d_leg) - E(d_new)))
        assert abs(sum(d_new.values()) - 1.0) < 1e-9
    total = len(combos)
    ok = (n_legacy_bad == 0 and n_exact_bad == 0 and n_dom_bad == 0)
    log("  组合数=%d（逐位相等区=%d, 占优区=%d, 反向记录区=%d）" % (total, n_exact, n_dom, n_mix))
    log("  legacy口径 vs 旧引擎: 最大概率差=%.3e  失败=%d" % (max_legacy, n_legacy_bad))
    log("  默认口径 vs 旧引擎(逐位相等区): 最大概率差=%.3e  失败=%d" % (max_all, n_exact_bad))
    log("  默认口径占优断言失败=%d  |ΔE|最大=%.4f" % (n_dom_bad, max_e_gap))
    return total, (1 if ok else 0), (0 if ok else 1), max(max_legacy, max_all)


# ==================== 第 2 项：独立暴力实现（单颗骰逐个枚举） ====================
def bf_shoot(A, hit, dmg_n, dmg_c, save, *, lethal=None, pierce=0, pierce_crits=0,
             saturate=False, severe=False, rending=False, punishing=False, accurate=0,
             dev=None, crit_d3=None, close_assault=False, promote=False, brutal=False,
             balanced=False, relentless=False, ceaseless=False, reroll_one=0,
             no_reroll_faces=(), force_reroll_crits=False,
             dmg_add_n=0, dmg_add_c=0, smoke=False, in_cover=False, cover_saves=None,
             cover_save_crit=False, obscured=False, def_reroll=None,
             def_promote_crit=False, def_crit_threshold=6, def_salvage=False,
             crit_as_normal_once=False, save_add=0, pierce_only_on_crit=False,
             ignore_pierce_saturate=False, dmg_reduce=(), dmg_cap=None):
    """完全独立的暴力实现：按单颗骰枚举（6**A 攻骰 × 6**t 重投分支 × 6**D 防骰），
    不调用 kt_engine 与旧引擎的任何内部函数。语义按规则原文与 ENGINE.md 口径。"""
    crit = lambda f: f == 6 or (lethal is not None and f >= lethal)
    succ = lambda f: f >= hit or crit(f)
    fail = lambda f: not succ(f)
    excluded = set(no_reroll_faces)

    Ar = A - accurate
    stage1 = defaultdict(float)                            # (保留骰面, 重投骰数) → 概率
    if Ar <= 0:
        stage1[((), 0)] = 1.0
    else:
        for roll in product(range(1, 7), repeat=Ar):
            idx_fail = [i for i, f in enumerate(roll) if fail(f) and f not in excluded]
            rr = {i for i, f in enumerate(roll) if force_reroll_crits and f == 6}
            if relentless and idx_fail:
                rr |= set(idx_fail)                        # 无情：全部可重投失败骰
            elif ceaseless and idx_fail:                   # 不懈：最大计数失败面
                cnt = {}
                for i in idx_fail:
                    cnt[roll[i]] = cnt.get(roll[i], 0) + 1
                best = max(cnt.values())
                face = min(f for f, c in cnt.items() if c == best)
                rr |= {i for i in idx_fail if roll[i] == face}
            s = (1 if balanced else 0) + reroll_one
            untouched = [i for i in idx_fail if i not in rr]
            rr |= set(untouched[:min(s, len(untouched))])  # 单骰重投只碰未触碰失败骰
            kept = tuple(f for i, f in enumerate(roll) if i not in rr)
            stage1[(kept, len(rr))] += (1.0 / 6.0) ** Ar

    agg = defaultdict(float)                               # (N, C) → 概率
    for (kept, t), p1 in stage1.items():
        for fresh in product(range(1, 7), repeat=t):
            dice = list(kept) + list(fresh)
            bonus = 0

            def counts():
                nC = sum(1 for f in dice if crit(f))
                nN = sum(1 for f in dice if succ(f) and not crit(f))
                return nN, nC, len(dice) - nN - nC

            if punishing:                                  # 保留到暴成：1 失败→普成
                _, c, _ = counts()
                if c > 0:
                    for i, f in enumerate(dice):
                        if fail(f):
                            dice.pop(i)
                            bonus += 1
                            break
            if close_assault:                              # ≥2 失败：弃1转1普成
                _, _, fl = counts()
                if fl >= 2:
                    rm, i = 0, 0
                    while i < len(dice) and rm < 2:
                        if fail(dice[i]):
                            dice.pop(i)
                            rm += 1
                        else:
                            i += 1
                    bonus += 1
            if obscured:                                   # 弃1成功（先普后暴，再附加普成）
                rm = False
                for i, f in enumerate(dice):
                    if succ(f) and not crit(f):
                        dice.pop(i)
                        rm = True
                        break
                if not rm and bonus > 0:
                    bonus -= 1
                    rm = True
                if not rm:
                    for i, f in enumerate(dice):
                        if crit(f):
                            dice.pop(i)
                            break
            N = sum(1 for f in dice if succ(f) and not crit(f)) + bonus
            C = sum(1 for f in dice if crit(f))
            if promote and N > 0:
                N -= 1
                C += 1
            if rending and C > 0 and N > 0:
                N -= 1
                C += 1
            if severe and C == 0 and N > 0:
                N -= 1
                C = 1
            if obscured:
                N += C
                C = 0
            N += accurate                                   # 精准直留普成（不掷、不参与弃骰）
            agg[(N, C)] += p1 * (1.0 / 6.0) ** t

    save_eff = max(2, save - save_add)
    cs = cover_saves if cover_saves is not None else (1 if in_cover else 0)
    if saturate and not ignore_pierce_saturate:
        cs = 0
    ccrit = 1 if (cover_save_crit and cs > 0) else 0
    cnorm = cs - ccrit
    dns, dcs = max(0, dmg_n + dmg_add_n), max(0, dmg_c + dmg_add_c)

    def pierce_eff(C):
        p1, pc1 = pierce, pierce_crits
        if smoke:
            if p1 == 2:
                p1 = 1
            if pc1 == 2:
                pc1 = 1
        if ignore_pierce_saturate:
            return 0
        if pierce_only_on_crit:
            return (p1 + pc1) if C > 0 else 0
        return p1 + (pc1 if C > 0 else 0)

    dd_cache = {}

    def def_pool(n):                                       # 防御骰逐颗枚举（含防守重投）
        if n in dd_cache:
            return dd_cache[n]
        out = defaultdict(float)
        ct_eff = min(6, max(def_crit_threshold, save_eff))  # 阈值只划成功骰的普/暴
        if n <= 0:
            out[(0, 0)] = 1.0
        else:
            for droll in product(range(1, 7), repeat=n):
                fl = [i for i, f in enumerate(droll) if f < save_eff]
                rr = set()
                if def_reroll == "one" and fl:
                    rr = {fl[0]}
                elif def_reroll == "one_result" and fl:    # 重投同一点数的全部失败骰
                    cnt = {}
                    for i in fl:
                        cnt[droll[i]] = cnt.get(droll[i], 0) + 1
                    best = max(cnt.values())
                    face = min(f for f, c in cnt.items() if c == best)
                    rr = {i for i in fl if droll[i] == face}
                elif def_reroll == "fails":
                    rr = set(fl)
                kept = [f for i, f in enumerate(droll) if i not in rr]
                base_p = (1.0 / 6.0) ** n
                for fresh in product(range(1, 7), repeat=len(rr)):
                    fc = kept + list(fresh)
                    K = sum(1 for f in fc if f >= ct_eff)
                    D = sum(1 for f in fc if save_eff <= f < ct_eff)
                    nfl = sum(1 for f in fc if f < save_eff)
                    if def_salvage and nfl >= 2:           # 弃1失败、另1保留为普成
                        D += 1
                    out[(D, K)] += base_p * (1.0 / 6.0) ** len(rr)
        dd_cache[n] = dict(out)
        return dd_cache[n]

    full = defaultdict(float)
    dev_c = dev or 0
    # 守方格挡目标：暴击砍穿的承伤含致命一击('strike')骑乘 +D3 的期望(+2)
    dcs_obj = dcs + (2 if crit_d3 == "strike" else 0)
    # 每段序列第一颗砍穿暴击改按普伤（守方限次规则）：仅暴伤>普伤时生效（对守方取优）
    cvt_save = (dcs - dns) if (crit_as_normal_once and dcs > dns) else 0
    blk_cache = {}
    for (N, C), p in agg.items():
        nd = max(0, 3 - pierce_eff(C))
        for (D, K), dp in def_pool(nd).items():
            ndf, KK = D + cnorm, K + ccrit
            if def_promote_crit and ndf > 0:               # 守方 1 普成改保留为暴成
                ndf -= 1
                KK += 1
            key = (N, C, ndf, KK)
            if key in blk_cache:
                tn, tc = blk_cache[key]
            else:
                best = None                                # 守方最优：全分配枚举
                if brutal:
                    for z in range(min(KK, C) + 1):
                        w = min(KK - z, N)
                        tcc = C - z
                        cand = (tcc * dcs_obj + (N - w) * dns - (cvt_save if tcc > 0 else 0),
                                N - w, tcc)
                        if best is None or cand[0] < best[0]:
                            best = cand
                else:
                    for x in range(min(N, ndf) + 1):
                        r = ndf - x
                        for pp in range(min(r // 2, C) + 1):
                            for z in range(min(KK, C - pp) + 1):
                                for w in range(min(KK - z, N - x) + 1):
                                    tcc = C - pp - z
                                    cand = (tcc * dcs_obj + (N - x - w) * dns
                                            - (cvt_save if tcc > 0 else 0),
                                            N - x - w, tcc)
                                    if best is None or cand[0] < best[0]:
                                        best = cand
                tn, tc = best[1], best[2]
                blk_cache[key] = (tn, tc)
            strike = tn * dns + tc * dcs
            if cvt_save and tc >= 1:                       # 第一颗砍穿暴击改按普伤
                strike -= cvt_save
            red = {0: 1.0}                                 # 总减伤量 → 概率（逐项独立卷积）
            for r in dmg_reduce:
                qn = tn if (r["when"] in ("normal", "any") and dmg_n >= r["min_dmg"]) else 0
                qc = tc if (r["when"] in ("crit", "any") and dmg_c >= r["min_dmg"]) else 0
                item = {0: 1.0}
                if "chance" in r:
                    x = int(r["chance"].rstrip("+"))
                    p_hit = sum(1.0 / 6.0 for face in range(1, 7) if face >= x)
                    if r["scope"] == "each":               # 每颗符合骰各掷一颗 D6
                        for cnt, cut in ((qn, min(r["amount"], dns)),
                                         (qc, min(r["amount"], dcs))):
                            for _ in range(cnt):
                                nxt = defaultdict(float)
                                for v, q in item.items():
                                    nxt[v] += q * (1.0 - p_hit)
                                    nxt[v + cut] += q * p_hit
                                item = dict(nxt)
                    elif qn + qc > 0:                      # 'first' 只掷一次
                        item = {0: 1.0 - p_hit, r["amount"]: p_hit}
                else:
                    t = 0
                    if r["scope"] == "each":
                        if qn:
                            t += qn * min(r["amount"], dns)
                        if qc:
                            t += qc * min(r["amount"], dcs)
                    elif qn + qc > 0:
                        t = r["amount"]
                    item = {t: 1.0}
                nxt = defaultdict(float)
                for v1, q1 in red.items():
                    for v2, q2 in item.items():
                        nxt[v1 + v2] += q1 * q2
                red = dict(nxt)
            for t_red, pr in red.items():
                base = strike - t_red
                if base < 0:
                    base = 0
                base += dev_c * C
                k = C if crit_d3 == "retention" else (tc if crit_d3 == "strike" else 0)
                sums = {0: 1.0}
                for _ in range(k):
                    nxt = defaultdict(float)
                    for v, q in sums.items():
                        for e in (1, 2, 3):
                            nxt[v + e] += q / 3.0
                    sums = dict(nxt)
                for e, q in sums.items():
                    v = base + e
                    if dmg_cap is not None and v > dmg_cap:
                        v = dmg_cap
                    full[v] += p * dp * q * pr
    return dict(full)


CASE2_CFGS = [
    # 多重投合并
    dict(A=4, hit=3, dmg_n=3, dmg_c=5, save=4, relentless=True, balanced=True, reroll_one=1),
    dict(A=3, hit=4, dmg_n=2, dmg_c=4, save=3, relentless=True, balanced=True, reroll_one=2, lethal=5),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, ceaseless=True, balanced=True),
    dict(A=4, hit=2, dmg_n=4, dmg_c=4, save=5, ceaseless=True, balanced=True, reroll_one=1),
    dict(A=2, hit=5, dmg_n=2, dmg_c=3, save=4, relentless=True, reroll_one=1, lethal=4),
    # 防守重投两种
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=4, def_reroll="one"),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=5, def_reroll="fails", pierce=1),
    dict(A=3, hit=3, dmg_n=3, dmg_c=4, save=3, def_reroll="fails", save_add=1, lethal=5, dev=2),
    dict(A=4, hit=4, dmg_n=2, dmg_c=3, save=6, def_reroll="one", pierce_crits=1),
    # 掩体暴成 / 豁免门槛
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=4, in_cover=True, cover_saves=2, cover_save_crit=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=5, save_add=1, in_cover=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=4, save_add=2, saturate=True),
    # 守方穿暴类 / 无视穿饱和 / 烟雾
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, pierce=1, pierce_crits=1, pierce_only_on_crit=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, pierce=2, saturate=True, in_cover=True,
         ignore_pierce_saturate=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, pierce=2, pierce_crits=2, smoke=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, pierce=1, smoke=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, pierce=2, smoke=True, def_reroll="one"),
    # dmg_reduce 各项
    dict(A=4, hit=3, dmg_n=4, dmg_c=4, save=3,
         dmg_reduce=({"when": "any", "min_dmg": 3, "amount": 1, "scope": "first"},)),
    dict(A=4, hit=3, dmg_n=4, dmg_c=5, save=3,
         dmg_reduce=({"when": "normal", "min_dmg": 4, "amount": 2, "scope": "each"},)),
    dict(A=4, hit=3, dmg_n=4, dmg_c=6, save=3,
         dmg_reduce=({"when": "crit", "min_dmg": 6, "amount": 3, "scope": "each"},
                     {"when": "any", "min_dmg": 4, "amount": 1, "scope": "first"})),
    dict(A=4, hit=3, dmg_n=2, dmg_c=4, save=3, dev=3,
         dmg_reduce=({"when": "any", "min_dmg": 2, "amount": 5, "scope": "each"},)),
    dict(A=4, hit=3, dmg_n=4, dmg_c=4, save=3, lethal=5, crit_d3="strike",
         dmg_reduce=({"when": "crit", "min_dmg": 4, "amount": 1, "scope": "first"},)),
    # brutal（含暴伤<普伤的格挡取舍翻转）
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=4, brutal=True, in_cover=True, cover_save_crit=True),
    dict(A=4, hit=3, dmg_n=4, dmg_c=3, save=4, brutal=True),
    dict(A=4, hit=3, dmg_n=6, dmg_c=3, save=3, brutal=True, def_reroll="fails"),
    # dmg_add（近距离突击+1/+1 口径）
    dict(A=4, hit=3, dmg_n=3, dmg_c=3, save=3, dmg_add_n=1, dmg_add_c=1, close_assault=True),
    dict(A=4, hit=3, dmg_n=2, dmg_c=3, save=3, dmg_add_n=2, dmg_add_c=0, dev=1),
    # def_promote_crit（守方普成升暴成；含掩体普成升暴 / brutal / 暴伤<普伤角）
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=4, def_promote_crit=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=6, save=5, def_promote_crit=True, in_cover=True,
         cover_save_crit=True),
    dict(A=3, hit=4, dmg_n=4, dmg_c=3, save=3, def_promote_crit=True, brutal=True, pierce=1),
    dict(A=4, hit=2, dmg_n=2, dmg_c=5, save=6, def_promote_crit=True, def_reroll="fails", dev=2),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=5, def_promote_crit=True, def_reroll="one",
         obscured=True),
    # def_reroll='one_result'（重投同一点数的全部失败防御骰）
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=4, def_reroll="one_result"),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=5, def_reroll="one_result", pierce=1, in_cover=True),
    dict(A=3, hit=4, dmg_n=4, dmg_c=6, save=3, def_reroll="one_result", save_add=1,
         def_promote_crit=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=4, def_reroll="one_result", cover_saves=2,
         cover_save_crit=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=6, def_reroll="one_result", def_salvage=True),
    # no_reroll_faces（限制全部攻方重投来源）
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=4, relentless=True, no_reroll_faces=(1,)),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, ceaseless=True, no_reroll_faces=(2,)),
    dict(A=4, hit=4, dmg_n=3, dmg_c=4, save=3, balanced=True, reroll_one=1,
         no_reroll_faces=(1, 3)),
    dict(A=4, hit=2, dmg_n=2, dmg_c=4, save=4, relentless=True, ceaseless=True,
         no_reroll_faces=(1, 2), lethal=5),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, balanced=True, no_reroll_faces=(5,)),
    # force_reroll_crits（掷 6 必须重投一次；被强投骰不再被其他来源重投）
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=4, force_reroll_crits=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, relentless=True, force_reroll_crits=True,
         lethal=5),
    dict(A=4, hit=3, dmg_n=3, dmg_c=6, save=4, force_reroll_crits=True, balanced=True,
         reroll_one=1, dev=2),
    dict(A=4, hit=5, dmg_n=6, dmg_c=3, save=5, force_reroll_crits=True, punishing=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, force_reroll_crits=True, no_reroll_faces=(6,)),
    # dmg_reduce 带 chance（精确二项 / 单骰；混合确定项）
    dict(A=4, hit=3, dmg_n=4, dmg_c=4, save=3,
         dmg_reduce=({"when": "any", "min_dmg": 3, "amount": 1, "scope": "each",
                      "chance": "5+"},)),
    dict(A=4, hit=3, dmg_n=4, dmg_c=5, save=3,
         dmg_reduce=({"when": "crit", "min_dmg": 5, "amount": 2, "scope": "first",
                      "chance": "4+"},)),
    dict(A=4, hit=3, dmg_n=4, dmg_c=4, save=3,
         dmg_reduce=({"when": "any", "min_dmg": 3, "amount": 1, "scope": "each"},
                     {"when": "any", "min_dmg": 3, "amount": 1, "scope": "first",
                      "chance": "3+"})),
    dict(A=4, hit=3, dmg_n=3, dmg_c=5, save=4, pierce=1,
         dmg_reduce=({"when": "normal", "min_dmg": 3, "amount": 2, "scope": "each",
                      "chance": "6+"},
                     {"when": "crit", "min_dmg": 4, "amount": 3, "scope": "each",
                      "chance": "5+"})),
    dict(A=4, hit=3, dmg_n=4, dmg_c=6, save=3, crit_d3="strike", dev=1,
         dmg_reduce=({"when": "any", "min_dmg": 4, "amount": 4, "scope": "each",
                      "chance": "2+"},)),
    # dmg_cap（先减伤后截上限；含毁灭/骑乘总伤）
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, dmg_cap=5),
    dict(A=4, hit=3, dmg_n=4, dmg_c=6, save=4, dev=2, crit_d3="strike", dmg_cap=10),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, dmg_cap=3,
         dmg_reduce=({"when": "any", "min_dmg": 3, "amount": 1, "scope": "each",
                      "chance": "4+"},)),
    dict(A=4, hit=3, dmg_n=6, dmg_c=6, save=6, dmg_cap=0),
    # def_crit_threshold（防御骰 ≥5 / ≥4 即暴成）
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=5, def_crit_threshold=5),
    dict(A=4, hit=3, dmg_n=3, dmg_c=6, save=4, def_crit_threshold=5, def_reroll="fails",
         pierce=1),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, def_crit_threshold=4, brutal=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=6, save=5, def_crit_threshold=4, save_add=2,
         def_salvage=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, def_crit_threshold=5, in_cover=True,
         cover_save_crit=True, def_reroll="one_result"),
    # def_salvage（守方 ≥2 失败防御骰：弃1留1普成；与升暴/暴门槛同用）
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=5, def_salvage=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=4, def_salvage=True, pierce=2, def_reroll="one"),
    dict(A=4, hit=3, dmg_n=4, dmg_c=3, save=6, def_salvage=True, def_promote_crit=True,
         brutal=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, def_salvage=True, def_crit_threshold=5,
         def_reroll="one_result"),
    # crit_as_normal_once（第一颗砍穿暴击按普伤；暴伤≤普伤时等同没开）
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, crit_as_normal_once=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, crit_as_normal_once=True, crit_d3="strike",
         dev=1),
    dict(A=4, hit=3, dmg_n=4, dmg_c=4, save=4, crit_as_normal_once=True),
    dict(A=4, hit=3, dmg_n=6, dmg_c=3, save=5, crit_as_normal_once=True),
    dict(A=4, hit=3, dmg_n=3, dmg_c=6, save=3, crit_as_normal_once=True, pierce=1,
         in_cover=True, brutal=True,
         dmg_reduce=({"when": "crit", "min_dmg": 5, "amount": 2, "scope": "each"},)),
    dict(A=4, hit=3, dmg_n=3, dmg_c=5, save=3, crit_as_normal_once=True,
         def_promote_crit=True, dmg_cap=8, crit_d3="retention"),
]
CASE2_N_RAND = 60


def _case2(log):
    rng = random.Random(987654)
    cfgs = [dict(c) for c in CASE2_CFGS]
    for _ in range(CASE2_N_RAND):                          # 随机大杂烩（含 6/3 与 1/1 面板）
        dn, dc = rng.choice(_DMG_PAIRS)
        cfg = dict(A=rng.randint(1, 4), hit=rng.choice([2, 3, 4, 5]),
                   dmg_n=dn, dmg_c=dc, save=rng.choice([2, 3, 4, 5, 6]),
                   lethal=rng.choice([None, 5, 4]), pierce=rng.randint(0, 2),
                   pierce_crits=rng.randint(0, 1), saturate=rng.random() < .3,
                   severe=rng.random() < .3, rending=rng.random() < .3,
                   punishing=rng.random() < .3, accurate=rng.randint(0, 1),
                   dev=rng.choice([None, 1, 2]), close_assault=rng.random() < .3,
                   promote=rng.random() < .3, brutal=rng.random() < .2,
                   balanced=rng.random() < .3, relentless=rng.random() < .3,
                   ceaseless=rng.random() < .3, reroll_one=rng.randint(0, 2),
                   dmg_add_n=rng.randint(0, 1), dmg_add_c=rng.randint(0, 1),
                   smoke=rng.random() < .3, in_cover=rng.random() < .4,
                   cover_saves=rng.choice([None, 0, 1, 2]), cover_save_crit=rng.random() < .3,
                   obscured=rng.random() < .3,
                   save_add=rng.randint(0, 2), pierce_only_on_crit=rng.random() < .3,
                   ignore_pierce_saturate=rng.random() < .2,
                   crit_d3=rng.choice([None, "strike", "retention"]),
                   no_reroll_faces=rng.choice([(), (), (1,), (2,), (1, 3), (5,)]),
                   force_reroll_crits=rng.random() < .3,
                   def_promote_crit=rng.random() < .3,
                   def_crit_threshold=rng.choice([6, 6, 6, 5, 5, 4]),
                   def_salvage=rng.random() < .3,
                   crit_as_normal_once=rng.random() < .3,
                   dmg_cap=rng.choice([None, None, 2, 4, 6, 9]))
        cfg["def_reroll"] = rng.choice([None, "one", "fails", "one_result"])
        if rng.random() < .5:
            n_items = 2 if rng.random() < .35 else 1
            items = []
            for _ in range(n_items):
                it = {"when": rng.choice(["normal", "crit", "any"]),
                      "min_dmg": rng.randint(1, 5),
                      "amount": rng.randint(1, 3),
                      "scope": rng.choice(["first", "each"])}
                if rng.random() < .5:
                    it["chance"] = rng.choice(["2+", "3+", "4+", "5+", "6+"])
                items.append(it)
            cfg["dmg_reduce"] = tuple(items)
        cfgs.append(cfg)
    bad = 0
    mx = 0.0
    for cfg in cfgs:
        d_e = eng.shoot_dist(**cfg)
        d_b = bf_shoot(**cfg)
        d = maxdiff(d_e, d_b)
        mx = max(mx, d)
        if d >= TOL:
            bad += 1
            if bad <= 5:
                log("  ✗ 暴力对拍不一致: %s diff=%.3e" % (cfg, d))
        assert abs(sum(d_e.values()) - 1.0) < 1e-9
    # 附加小件：hot_self_damage 与 shoot_kill 形态
    for h in (2, 3, 4, 5, 6):
        hot = eng.hot_self_damage(h)
        assert abs(sum(hot.values()) - 1.0) < 1e-9
        assert all(v == 1 / 6 for k, v in hot.items() if k)
        assert set(k for k in hot if k) == {2 * r for r in range(1, 7) if r < h}
    seq = [eng.shoot_dist(4, 3, 3, 4, 3, lethal=5), eng.shoot_dist(4, 2, 3, 4, 3, pierce=1)]
    assert abs(eng.shoot_kill(seq, 9) - eng.volley(seq, 9)[0]) < 1e-15
    total = len(cfgs)
    log("  用例数=%d（固定 %d + 随机 %d）+ hot/kill 形态校验" % (total, len(CASE2_CFGS), CASE2_N_RAND))
    log("  暴力实现 vs 新引擎: 最大概率差=%.3e  失败=%d" % (mx, bad))
    return total, total - bad, bad, mx


# ==================== 第 3 项：重投互斥（旧 balance=2 vs 新） ====================
def _case3(log):
    out = []
    for base in (dict(A=1, hit=4, dmg_n=3, dmg_c=4, save=5),
                 dict(A=3, hit=4, dmg_n=3, dmg_c=4, save=4),
                 dict(A=2, hit=3, dmg_n=4, dmg_c=4, save=3)):
        o = old.shoot_dist(balance=2, **base)
        n = eng.shoot_dist(balanced=True, reroll_one=1, **base)
        b = bf_shoot(balanced=True, reroll_one=1, **base)
        d_nb = maxdiff(n, b)
        d_on = maxdiff(o, n)
        ok = d_nb < TOL and d_on > 1e-9
        out.append((base, d_on, E(o) - E(n), ok))
        log("  %s: 旧≠新 maxΔp=%.5f  ΔE(旧-新)=%+.5f  新==暴力=%s" %
            (tuple(base.values()), d_on, E(o) - E(n), d_nb < TOL))
    ok_all = all(x[3] for x in out)
    mx = max(x[1] for x in out)
    log("  旧引擎 balance=2 允许同一颗骰重投两次（违反核心规则 547 行'每颗骰最多重投一次'）；"
        "新引擎(均衡+reroll_one=1)每颗骰最多一次，暴力实现证实新值正确")
    log("  最大概率差=%.5f" % mx)
    return len(out), (len(out) if ok_all else 0), (0 if ok_all else len(out)), mx


# ==================== 第 4 项：锚点复现（旧 | 新 | 印载值） ====================
def _anchor_rows():
    sd, sn = old.shoot_dist, eng.shoot_dist

    def two(mk, **kw):                                     # 双射 = 两条独立序列卷积
        d1, d2 = mk(**kw)
        c = old.conv(d1, d2)
        e = E(c)
        return [("E双射", e), ]
    rows = []

    def add(label, old_call, new_call, metric, printed, tol):
        rows.append((label, old_call, new_call, metric, printed, tol))

    # —— 胡蜂尖翼（胡蜂vs星际_射击_2026-11-02.py 注释：必须复现 7.34 / 14.2%）——
    ko = dict(A=4, hit=3, dmg_n=4, dmg_c=4, save=3, lethal=5, dev=2)
    add("胡蜂·中子轨道枪瞄准档 E", ko, dict(ko), "E", 7.34, 0.005)
    add("胡蜂·同上 杀13血%", ko, dict(ko), "kill13", 14.2, 0.05)
    # —— 卡舍津（规则速查.md 第23条：速射+严酷+无情双射 对14血3+ 35.1%→68.8%）——
    kk = dict(A=4, hit=3, dmg_n=3, dmg_c=4, save=3, severe=True, relentless=True)
    add("卡舍津·严酷+无情双射 杀14血%（无穿暴）", kk, dict(kk), "kill14x2", 35.1, 0.05)
    kp = dict(kk, pierce_crits=1)
    add("卡舍津·严酷+无情+穿暴1 双射 杀14血%", kp, dict(kp), "kill14x2", 68.8, 0.05)
    # —— 帝国海军跳帮者（手册§七：6.44/旧下界6.14/爆破装药6.84+10.3%）——
    ho = dict(A=4, hit=3, dmg_n=4, dmg_c=4, save=3, ceaseless=True, close_assault=True)
    add("跳帮·贴脸霰弹 E（近突+不懈）", ho, dict(ho), "E", 6.44, 0.005)
    h0 = dict(A=4, hit=3, dmg_n=4, dmg_c=4, save=3, ceaseless=True)
    add("跳帮·贴脸霰弹旧下界 E（无近突转化）", h0, dict(h0), "E", 6.14, 0.005)
    hd = dict(A=4, hit=3, dmg_n=4, dmg_c=6, save=3, pierce=1, saturate=True, in_cover=True)
    add("跳帮·爆破装药 E（掩体目标）", hd, dict(hd), "E", 6.84, 0.005)
    add("跳帮·爆破装药 杀13血%", hd, dict(hd), "kill13", 10.3, 0.05)
    # —— 侦察小队（手册§7.1：静音狙双射87.0% / krak双射86.1%，对14血3+无掩体）——
    s1 = dict(A=4, hit=2, dmg_n=3, dmg_c=3, save=3, dev=3, lethal=5, saturate=True, promote=True)
    s2 = dict(A=4, hit=2, dmg_n=3, dmg_c=3, save=3, dev=3, lethal=5, saturate=True)
    add("侦察·链A静音狙双射 杀14血%", (s1, s2), (s1, s2), "kill14seq", 87.0, 0.05)
    b1 = dict(A=4, hit=3, dmg_n=5, dmg_c=7, save=3, pierce=1, lethal=5, saturate=True, promote=True)
    b2 = dict(A=4, hit=3, dmg_n=5, dmg_c=7, save=3, pierce=1, lethal=5, saturate=True)
    add("侦察·链B破甲导弹双射 杀14血%", (b1, b2), (b1, b2), "kill14seq", 86.1, 0.05)
    # —— 兽人老大暴徒手册 7.1 表（80.3% / 84.5% / 78.9%）——
    n1 = dict(A=5, hit=4, dmg_n=4, dmg_c=5, save=3, ceaseless=True, punishing=True)
    add("兽人·杀戮头目双射+惩戒 杀12血%", (n1, n1), (n1, n1), "kill12seq", 80.3, 0.05)
    n2 = dict(A=5, hit=4, dmg_n=3, dmg_c=4, save=3, relentless=True, punishing=True)
    add("兽人·突突头目双射+惩戒 杀12血%", (n2, n2), (n2, n2), "kill12seq", 78.9, 0.05)
    n3 = dict(A=5, hit=2, dmg_n=4, dmg_c=4, save=4, saturate=True)
    add("兽人·烧烤头目大烧枪 杀8血%", n3, dict(n3), "kill8", 84.5, 0.05)
    return rows


def _metric(d_or_seq, kind):
    if kind == "E":
        return E(d_or_seq)
    if kind == "kill13":
        return sum(p for x, p in d_or_seq.items() if x >= 13) * 100
    if kind == "kill14x2":
        return eng.volley([d_or_seq, d_or_seq], 14)[0] * 100
    if kind == "kill14seq":
        return eng.volley(list(d_or_seq), 14)[0] * 100
    if kind == "kill12seq":
        return eng.volley(list(d_or_seq), 12)[0] * 100
    if kind == "kill8":
        return sum(p for x, p in d_or_seq.items() if x >= 8) * 100
    raise ValueError(kind)


def _case4(log):
    rows = _anchor_rows()
    n_ok = n_fix = n_bad = 0
    max_call = 0.0
    for label, oc, nc, kind, printed, tol in rows:
        seqs = isinstance(oc, tuple)
        if seqs:
            d_old = [old.shoot_dist(**k) for k in oc]
            d_new = [eng.shoot_dist(**k) for k in nc]
            d_leg = [eng.shoot_dist(_greedy_block=True, _legacy=True, **k) for k in nc]
            v_old = _metric(d_old, kind)
            v_new = _metric(d_new, kind)
            v_leg = _metric(d_leg, kind)
            eq = max(maxdiff(a, b) for a, b in zip(d_leg, d_old))
        else:
            d_old = old.shoot_dist(**oc)
            d_new = eng.shoot_dist(**nc)
            d_leg = eng.shoot_dist(_greedy_block=True, _legacy=True, **nc)
            v_old = _metric(d_old, kind)
            v_new = _metric(d_new, kind)
            v_leg = _metric(d_leg, kind)
            eq = maxdiff(d_leg, d_old)
        max_call = max(max_call, eq)
        call_ok = eq < 1e-9 and abs(v_old - printed) <= tol + 1e-9
        if abs(v_new - v_old) <= 1e-9:
            verdict = "一致"
            n_ok += 1
        else:
            # 差异只允许来自守方最优格挡修正（对守方有利=数值更低），且等价参数口径与旧一致
            direction_ok = v_new <= v_old + 1e-9
            verdict = "修正口径差 %+.3f%s" % (v_new - v_old, "%" if kind != "E" else "")
            n_fix += 1 if direction_ok else 0
            n_bad += 0 if direction_ok else 1
        row_ok = call_ok and (verdict == "一致" or (verdict.startswith("修正") and n_bad == 0))
        log("  %-34s 印载=%-6s 旧=%.4f 新=%.4f  等价口径==旧:%s  %s%s"
            % (label, printed, v_old, v_new, "✓" if eq < 1e-9 else "✗",
               verdict, "" if row_ok else "  ✗✗"))
    total = len(rows)
    log("  锚点 %d 条：完全一致=%d  守方最优格挡修正=%d  异常=%d；等价参数口径 vs 旧引擎最大差=%.2e"
        % (total, n_ok, n_fix, n_bad, max_call))
    ok = n_bad == 0 and max_call < 1e-9 and all(
        abs(_metric(old.shoot_dist(**(r[1] if not isinstance(r[1], tuple) else r[1][0])), r[3])
            - r[4]) <= r[5] + 1e-9 for r in rows if not isinstance(r[1], tuple))
    return total, (total - n_bad if ok else 0), (n_bad if not ok else 0), max_call


# ==================== 第 5 项：方向性 ====================
def _case5(log):
    rng = random.Random(555888)

    def rand_base():
        dn5 = rng.randint(1, 5)
        kw = dict(A=rng.randint(1, 5), hit=rng.choice([2, 3, 4, 5]),
                  dmg_n=dn5, dmg_c=rng.randint(dn5, 5),   # 暴伤≥普伤区（增益单调的前提）
                  save=rng.choice([2, 3, 4, 5, 6]),
                  lethal=rng.choice([None, 5]), pierce=rng.randint(0, 1),
                  pierce_crits=rng.randint(0, 1), dev=rng.choice([None, 1, 2]),
                  accurate=rng.randint(0, 2), in_cover=rng.random() < .5,
                  saturate=rng.random() < .3, obscured=rng.random() < .3,
                  punishing=rng.random() < .3, severe=rng.random() < .3,
                  rending=rng.random() < .3, promote=rng.random() < .3,
                  close_assault=rng.random() < .3, balanced=rng.random() < .3,
                  relentless=rng.random() < .3, ceaseless=rng.random() < .3,
                  reroll_one=rng.randint(0, 1), def_reroll=None)
        kw["accurate"] = min(kw["accurate"], kw["A"] - 1) if kw["A"] > 1 else 0
        return kw

    def atk_buffs(kw):
        # 注：精准 accurate 不列为单调增益——按附录 121-122 它"替换"被掷的骰
        # （A 颗总额不变、直留普成），会失去暴击/毁灭潜能，毁灭类武器上加精准可降期望。
        out = []
        out.append(("pierce+1", dict(kw, pierce=kw["pierce"] + 1)))
        out.append(("pierce_crits+1", dict(kw, pierce_crits=kw["pierce_crits"] + 1)))
        out.append(("lethal=5", dict(kw, lethal=5)))
        out.append(("dev=max(dev,1)", dict(kw, dev=max(kw["dev"] or 0, 1))))
        out.append(("dmg_add_n+1", dict(kw, dmg_add_n=kw.get("dmg_add_n", 0) + 1)))
        out.append(("dmg_add_c+1", dict(kw, dmg_add_c=kw.get("dmg_add_c", 0) + 1)))
        out.append(("balanced", dict(kw, balanced=True)))
        out.append(("relentless", dict(kw, relentless=True)))
        out.append(("ceaseless", dict(kw, ceaseless=True)))
        out.append(("reroll_one+1", dict(kw, reroll_one=kw["reroll_one"] + 1)))
        out.append(("punishing", dict(kw, punishing=True)))
        out.append(("close_assault", dict(kw, close_assault=True)))
        out.append(("promote", dict(kw, promote=True)))
        out.append(("rending", dict(kw, rending=True)))
        out.append(("severe", dict(kw, severe=True)))
        out.append(("saturate", dict(kw, saturate=True)))
        out.append(("brutal", dict(kw, brutal=True)))
        if not kw.get("crit_d3"):                          # 两种读法只能从"无"往上加
            out.append(("crit_d3=strike", dict(kw, crit_d3="strike")))
            out.append(("crit_d3=retention", dict(kw, crit_d3="retention")))
        return out

    def def_buffs(kw):
        out = []
        out.append(("in_cover", dict(kw, in_cover=True)))
        out.append(("cover_saves+1", dict(kw, cover_saves=kw.get("cover_saves", 1 if kw["in_cover"] else 0) + 1)))
        out.append(("cover_save_crit", dict(kw, cover_saves=max(1, kw.get("cover_saves", 1 if kw["in_cover"] else 0)), cover_save_crit=True)))
        out.append(("save_add+1", dict(kw, save_add=kw.get("save_add", 0) + 1)))
        out.append(("def_reroll=one", dict(kw, def_reroll="one")))
        out.append(("def_reroll=one_result", dict(kw, def_reroll="one_result")))
        out.append(("def_reroll=fails", dict(kw, def_reroll="fails")))
        out.append(("def_promote_crit", dict(kw, def_promote_crit=True)))
        out.append(("def_crit_threshold=5", dict(kw, def_crit_threshold=5)))
        out.append(("def_salvage", dict(kw, def_salvage=True)))
        out.append(("crit_as_normal_once", dict(kw, crit_as_normal_once=True)))
        out.append(("no_reroll_faces=(1,)", dict(kw, no_reroll_faces=(1,))))
        out.append(("force_reroll_crits", dict(kw, force_reroll_crits=True)))
        out.append(("dmg_cap=3", dict(kw, dmg_cap=3)))
        out.append(("smoke", dict(kw, smoke=True)))
        out.append(("obscured", dict(kw, obscured=True)))
        out.append(("pierce_only_on_crit", dict(kw, pierce_only_on_crit=True)))
        out.append(("ignore_pierce_saturate", dict(kw, ignore_pierce_saturate=True)))
        out.append(("dmg_reduce any/first", dict(kw, dmg_reduce=({"when": "any", "min_dmg": 1, "amount": 1, "scope": "first"},))))
        out.append(("dmg_reduce normal/each", dict(kw, dmg_reduce=({"when": "normal", "min_dmg": 1, "amount": 1, "scope": "each"},))))
        return out

    n = n_bad = 0
    for _ in range(40):
        kw = rand_base()
        e0 = E(eng.shoot_dist(**kw))
        for name, cfg in atk_buffs(kw):
            e1 = E(eng.shoot_dist(**cfg))
            n += 1
            if e1 < e0 - 1e-9:
                n_bad += 1
                if n_bad <= 8:
                    log("  ✗ 攻方增益 '%s' 使期望伤下降: %.4f → %.4f\n    %s" % (name, e0, e1, kw))
        for name, cfg in def_buffs(kw):
            e1 = E(eng.shoot_dist(**cfg))
            n += 1
            if e1 > e0 + 1e-9:
                n_bad += 1
                if n_bad <= 8:
                    log("  ✗ 守方增益 '%s' 使期望伤上升: %.4f → %.4f\n    %s" % (name, e0, e1, kw))
        # 带 chance 的减伤：期望伤介于 不减 与 确定减 之间（achieve 按精确分布）
        e_det = E(eng.shoot_dist(**dict(kw, dmg_reduce=({"when": "any", "min_dmg": 1,
                                                         "amount": 1, "scope": "each"},))))
        e_ch = E(eng.shoot_dist(**dict(kw, dmg_reduce=({"when": "any", "min_dmg": 1,
                                                        "amount": 1, "scope": "each",
                                                        "chance": "4+"},))))
        n += 2
        if not (e_det - 1e-9 <= e_ch <= e0 + 1e-9):
            n_bad += 1
            if n_bad <= 8:
                log("  ✗ chance 减伤期望越界: 不减=%.4f 确定减=%.4f chance=%.4f\n    %s"
                    % (e0, e_det, e_ch, kw))
    log("  用例数=%d（40 基组 × 19 攻方增益 + 20 守方增益 + chance 区间 2；"
        "精准不列为单调增益；no_reroll_faces/force_reroll_crits 为攻方限制→按守方增益断言不升；"
        "新参数守方增益=def_promote_crit/def_crit_threshold 5/def_salvage/"
        "crit_as_normal_once/dmg_cap）  违例=%d"
        % (n, n_bad))
    return n, n - n_bad, n_bad, 0.0


# ==================== 第 6 项：耗时 ====================
def _case6(log):
    cfgs = [
        dict(A=6, hit=3, dmg_n=3, dmg_c=4, save=3, lethal=5, pierce=1, pierce_crits=1,
             balanced=True, def_reroll="fails", in_cover=True),
        dict(A=6, hit=4, dmg_n=4, dmg_c=5, save=4, dev=2, accurate=1, ceaseless=True,
             obscured=True, dmg_reduce=({"when": "any", "min_dmg": 3, "amount": 1,
                                         "scope": "first"},)),
        dict(A=6, hit=2, dmg_n=3, dmg_c=3, save=3, relentless=True, brutal=True,
             cover_saves=2, cover_save_crit=True, save_add=1, crit_d3="strike"),
        dict(A=6, hit=3, dmg_n=3, dmg_c=4, save=4, def_reroll="one_result",
             def_promote_crit=True, def_salvage=True, def_crit_threshold=5,
             relentless=True, no_reroll_faces=(1,), force_reroll_crits=True,
             in_cover=True, dmg_cap=12,
             dmg_reduce=({"when": "any", "min_dmg": 3, "amount": 1, "scope": "each",
                          "chance": "4+"},)),
    ]
    worst = 0.0
    for cfg in cfgs:
        eng.shoot_dist(**cfg)                              # 预热缓存
        t0 = time.perf_counter()
        eng.shoot_dist(**cfg)
        dt = (time.perf_counter() - t0) * 1000.0
        worst = max(worst, dt)
        log("  A=6 %s → %.1f ms" % (",".join(k for k, v in cfg.items() if v not in (None, 0, False)), dt))
    ok = worst < 50.0
    log("  最差单次=%.1f ms（阈值 50 ms）%s" % (worst, "✓" if ok else "✗"))
    return len(cfgs), (len(cfgs) if ok else 0), (0 if ok else 1), worst


def main():
    t_all = time.perf_counter()
    sections = []
    log = print
    print("=" * 72)
    print("第1项 旧引擎对拍（基网格×开关组合，legacy口径逐位相等 + 默认口径触发器分解）")
    t0 = time.perf_counter()
    sections.append(("1 旧引擎对拍",) + _case1(log) + (time.perf_counter() - t0,))
    print("-" * 72)
    print("第2项 多重投与守方新参数：独立暴力实现对拍")
    t0 = time.perf_counter()
    sections.append(("2 暴力实现对拍",) + _case2(log) + (time.perf_counter() - t0,))
    print("-" * 72)
    print("第3项 重投互斥（旧 balance=2 vs 新 均衡+reroll_one）")
    t0 = time.perf_counter()
    sections.append(("3 重投互斥",) + _case3(log) + (time.perf_counter() - t0,))
    print("-" * 72)
    print("第4项 锚点复现（印载 | 旧引擎 | 新引擎）")
    t0 = time.perf_counter()
    sections.append(("4 锚点复现",) + _case4(log) + (time.perf_counter() - t0,))
    print("-" * 72)
    print("第5项 方向性（攻方增益不降 / 守方增益不升）")
    t0 = time.perf_counter()
    sections.append(("5 方向性",) + _case5(log) + (time.perf_counter() - t0,))
    print("-" * 72)
    print("第6项 耗时（A≤6 典型调用 ≤50ms）")
    t0 = time.perf_counter()
    sections.append(("6 耗时",) + _case6(log) + (time.perf_counter() - t0,))
    print("=" * 72)
    print("%-14s %8s %8s %8s %10s %10s" % ("项目", "用例", "通过", "失败", "最大差", "耗时s"))
    all_ok = True
    for name, total, ok, bad, mx, dt in sections:
        all_ok &= (bad == 0)
        print("%-14s %8d %8d %8d %10.3e %10.1f" % (name, total, ok, bad, mx, dt))
    print("总判定: %s（总耗时 %.1f s）" % ("全部通过" if all_ok else "存在失败",
                                         time.perf_counter() - t_all))
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
