#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""胡蜂尖翼 vs 星际战士 对刀模拟 — 2026-11-02（⚠对刀引擎v1.6b未过实战验收，全表待验收）
战略计谋【螫刺】下全队爪=3/3+ 3/4·致命5+·Shock（hit+1来自计策，逐字已核）。
对照方=13血星际战士·拳 4/3+ 3/4（矩阵基准"星际战士拳"同面板、归属血量改13）。
变体：支援(+1命中=速查14b支援条款)；侵略兴奋剂(不息)——对刀引擎无Ceaseless，
  以balance=1(单骰重投)为下界近似并注明；恶毒蜂毒(近战暴击+D3)未入对刀引擎=注；
  硬化外骨骼(受击普伤≥4减1)未入引擎=注(方向=强化蜂兵防御)。
"""
import importlib.util, os
from collections import defaultdict

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("dd3", os.path.join(_HERE, "对刀计算器.py"))
dd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dd)
Duel, pool_dist = dd.Duel, dd.pool_dist

def run(att, dfn, m_shock=False, f_shock=False, label=""):
    """att/dfn=(hp, A, hit, dn, dc, lethal, balance)。返回 E造/E承/杀率。"""
    aHp, aA, aH, aDn, aDc, aL, aB = att
    fHp, fA, fH, fDn, fDc, fL, fB = dfn
    mp = pool_dist(aA, aH + (1 if 2 * aHp < aHp else 0), aL, aB)
    fp = pool_dist(fA, fH + (1 if 2 * fHp < fHp else 0), fL, fB)
    s = Duel(aDn, aDc, fDn, fDc, aHp, fHp, first=0, m_shock=m_shock, f_shock=f_shock)
    dist = defaultdict(float)
    for (mN, mC), p1 in mp.items():
        for (fN, fC), p2 in fp.items():
            _, (mh, fh) = s.solve(mN, mC, fN, fC, aHp, fHp, 0)
            dist[(max(mh, 0), max(fh, 0))] += p1 * p2
    t = sum(dist.values())
    e_out = sum((fHp - fh) * p for (mh, fh), p in dist.items()) / t
    e_in = sum((aHp - mh) * p for (mh, fh), p in dist.items()) / t
    ka = sum(p for (mh, fh), p in dist.items() if fh <= 0) / t
    kd = sum(p for (mh, fh), p in dist.items() if mh <= 0) / t
    inj = sum(p for (mh, fh), p in dist.items() if fh > 0 and 2 * fh < fHp) / t
    return e_out, e_in, ka, kd, inj

# 武器（血量, A, hit, dn, dc, lethal, balance）
CLAW = (9, 3, 4, 3, 4, None, 0)                 # 裸爪 3/4+ 3/4（9血蜂兵）
CLAW_STG = (9, 3, 3, 3, 4, 5, 0)                # 螫刺爪 3/3+ 3/4·致命5+（Shock由flag传）
CLAW_STG_SUP = (9, 3, 2, 3, 4, 5, 0)            # 螫刺+支援(命中2+)
CLAW_STG_STIM = (9, 3, 3, 3, 4, 5, 1)           # 螫刺+侵略兴奋剂(不息≈单骰重投下界)
FIST = (13, 4, 3, 3, 4, None, 0)                # 星际拳 4/3+ 3/4（13血）
FIST_SUP = (13, 4, 2, 3, 4, None, 0)            # 星际拳+支援(2+)

print("== 蜂兵冲星际（m=蜂兵，先手）==")
for lbl, a, shock in [("裸爪→拳(对照)", CLAW, False),
                       ("螫刺爪→拳", CLAW_STG, True),
                       ("螫刺爪+支援(2+)→拳", CLAW_STG_SUP, True),
                       ("螫刺爪+兴奋剂(不息近似)→拳", CLAW_STG_STIM, True)]:
    eo, ei, ka, kd, inj = run(a, FIST, m_shock=shock)
    print(f"{lbl}: {eo:.1f}/{ei:.1f} | 杀{ka*100:.0f}%↔{kd*100:.0f}% (星际受创{inj*100:.0f}%)")

print()
print("== 星际冲蜂兵（m=星际，先手；蜂兵无反击先手）==")
for lbl, f, fshock in [("拳→裸爪(对照)", CLAW, False),
                        ("拳→螫刺爪(防御同面板)", CLAW_STG, True),
                        ("拳+支援(2+)→螫刺爪", CLAW_STG, True)]:
    eo, ei, ka, kd, inj = run(FIST_SUP if "支援" in lbl else FIST, f, f_shock=fshock)
    print(f"{lbl}: {eo:.1f}/{ei:.1f} | 杀{ka*100:.0f}%↔{kd*100:.0f}% (蜂兵反杀={kd*100:.0f}%)")

print()
print("注：恶毒蜂毒(近战暴击+D3伤)未入对刀引擎——上面螫刺行的杀率是下界；")
print("    硬化外骨骼(受击普伤≥4的骰-1伤)未入引擎——星际拳3/4伤不受它影响(3<4)，仅对暴4有效=微弱；")
print("    侵略兴奋剂原文=Ceaseless(重投一种点数全部骰)，引擎只支持单骰重投=下界近似。")

print()
print("== 扩展层（2026-11-02二跑：螫刺经队长Commune=0CP常开+恶毒蜂毒Vicious Venom入模）==")
print("# 蜂毒逐字：fighting中暴击strike→+D3伤。建模=暴伤4+D3期望→dc=6（期望近似，方差注记：")
print("#   即使全掷1，2暴(4+1)×2+1普(3)=13——蜂毒下'两暴一普'即必杀线，dc=6近似对杀率略保守）")
print("# 蜂毒反击适用性=两读：硬化外骨骼写'fighting or retaliating'而蜂毒只写'fighting'——")
print("#   按用词差异倾向仅主动Fight生效；反打行按不带蜂毒跑")
CLAW_STG_VNM = (9, 3, 3, 3, 6, 5, 0)     # 螫刺+蜂毒(dc=6期望近似)
CLAW_STG_VNM_SUP = (9, 3, 2, 3, 6, 5, 0)
CLAW_STG_VNM_STIM = (9, 3, 3, 3, 6, 5, 1)
CLAW_STG_VNM_FULL = (9, 3, 2, 3, 6, 5, 1)
for lbl, a in [("螫刺+蜂毒→拳", CLAW_STG_VNM),
               ("螫刺+蜂毒+支援(2+)", CLAW_STG_VNM_SUP),
               ("螫刺+蜂毒+兴奋剂(bal1)", CLAW_STG_VNM_STIM),
               ("★满配=螫刺+蜂毒+支援+兴奋剂", CLAW_STG_VNM_FULL)]:
    eo, ei, ka, kd, inj = run(a, FIST, m_shock=True)
    print(f"{lbl}: {eo:.1f}/{ei:.1f} | 杀{ka*100:.0f}%↔{kd*100:.0f}% (星际受创{inj*100:.0f}%)")
eo, ei, ka, kd, _ = run(FIST, CLAW_STG, f_shock=True)
print(f"拳→螫刺爪(无蜂毒·若两读裁反击带蜂毒则蜂兵反杀>0): {eo:.1f}/{ei:.1f} | 杀{ka*100:.0f}%↔{kd*100:.0f}%")
