#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""胡蜂尖翼 vs 13血3+甲星际战士 射击对位 — 2026-11-02（已验收射击引擎）
场景维度：无掩体/轻掩体（掩体豁免骰）× 饱和剥掩 × 常驻与条件增益
（共圣重投=balance1；战士本能=auto_norm1精准1；空中掠食=平衡；中子过载=暴击即+D3→crit_d3='retention'）
交叉核对锚点：手册§七"瞄准档 vs 13血3+甲无掩体=7.34/杀14.2%"（2026-10-13引擎跑）必须复现。
Blast2寸次目标/中子碎片挂标D3每激活=场景层注记不入表。
"""
from 造伤计算器 import shoot_dist

S3 = 3  # 星际战士3+甲
HP = 13

def capped(dist):
    return dist

def E(dist):
    return sum(d * p for d, p in dist.items())

def killP(dist, hp=HP):
    return sum(p for d, p in dist.items() if d >= hp)

def row(label, dist):
    print(f"| {label} | {E(dist):5.2f} | {killP(dist)*100:5.1f}% |")

print("锚点复算：中子轨道枪瞄准 4/3+ 4/4 Dev2致命5+ 无掩体（应≈7.34/14.2%）")
anchor = shoot_dist(4, 3, 4, 4, S3, lethal=5, dev=2)
row("  锚点行", anchor)

print()
print("## 胡蜂典型枪 vs 13血3+甲（列=期望伤|单发杀）")
print("| 线 | E伤 | 杀13血 |")
print("|---|---|---|")
rows = [
    # (标签, A, hit, dn, dc, kwargs)
    ("中子轨道枪·瞄准 4/3+ 4/4 Dev2致命5+｜无掩体", 4, 3, 4, 4, dict(lethal=5, dev=2)),
    ("同上｜轻掩体", 4, 3, 4, 4, dict(lethal=5, dev=2, in_cover=True)),
    ("瞄准+空中掠食(平衡)｜无掩体", 4, 3, 4, 4, dict(lethal=5, dev=2, balance=1)),
    ("瞄准+平衡｜轻掩体", 4, 3, 4, 4, dict(lethal=5, dev=2, balance=1, in_cover=True)),
    ("中子轨道枪·标准 4/4+ 4/4 Dev2｜无掩体", 4, 4, 4, 4, dict(dev=2)),
    ("同上｜轻掩体", 4, 4, 4, 4, dict(dev=2, in_cover=True)),
    ("领袖中子爆破枪 4/3+ 3/3 Dev2｜无掩体", 4, 3, 3, 3, dict(dev=2)),
    ("同上｜轻掩体", 4, 3, 3, 3, dict(dev=2, in_cover=True)),
    ("战士中子爆破枪 4/4+ 3/3 Dev2｜无掩体", 4, 4, 3, 3, dict(dev=2)),
    ("战士版+战士本能(精准1)｜无掩体", 4, 4, 3, 3, dict(dev=2, auto_norm=1)),
    ("战士版+精准1｜轻掩体", 4, 4, 3, 3, dict(dev=2, auto_norm=1, in_cover=True)),
    ("战士版+精准1+共圣重投(平衡)｜无掩体", 4, 4, 3, 3, dict(dev=2, auto_norm=1, balance=1)),
    ("暗影种中子手雷 4/4+ 3/3 Dev2饱和限1｜无掩体", 4, 4, 3, 3, dict(dev=2, saturate=True)),
    ("同上｜轻掩体(饱和剥离→应=无掩体行)", 4, 4, 3, 3, dict(dev=2, saturate=True, in_cover=True)),
    ("蜂群卫喷火 4/2+ 3/3 饱和洪流2寸｜无掩体", 4, 2, 3, 3, dict(saturate=True)),
    ("同上｜轻掩体(饱和剥离)", 4, 2, 3, 3, dict(saturate=True, in_cover=True)),
]
for lbl, A, h, dn, dc, kw in rows:
    row(lbl, shoot_dist(A, h, dn, dc, S3, **kw))

print()
print("## 贴脸暴击流（交战计策中子过载：暴击即+D3，需本激活移动/飞行过+4寸内）")
for lbl, A, h, dn, dc, kw in [
    ("瞄准档+中子过载｜无掩体", 4, 3, 4, 4, dict(lethal=5, dev=2, crit_d3='retention')),
    ("战士版+精准1+中子过载｜无掩体", 4, 4, 3, 3, dict(dev=2, auto_norm=1, crit_d3='retention')),
    ("领袖版+中子过载｜无掩体", 4, 3, 3, 3, dict(dev=2, crit_d3='retention')),
]:
    row(lbl, shoot_dist(A, h, dn, dc, S3, **kw))

print()
print("## 汇总读法")
print("· 掩体惩罚：瞄准档-1.5~2伤/杀率腰斩；饱和武器(手雷/喷火)掩体惩罚=0")
print("· 恶毒蜂毒(近战暴击+D3)与硬化外骨骼为近战/防御件，见对刀脚本")
print("· 长针中子碎片挂标=每激活每枚D3(场景层)；爆2寸次目标掩体随主目标(core FAQ)")

print()
print("== 扩展层（2026-11-02二跑：队长Commune规则+共圣点管够）==")
print("# Commune逐字(手册原漏录)：选人时队长额外指定一条战略计策，队长在场且不在敌控内→该计策0CP常开")
print("# 共圣点用途逐字=仅四项(锁目标/锁冲锋/任务+1/每射限1重投)——计策走CP不走共圣")
print("# 点数管够=每射都叠共圣重投(bal1)，与空中掠食平衡(bal1)叠加=bal2")
for lbl, kw in [
    ("瞄准+掠食+共圣重投(bal2)｜无掩体", dict(lethal=5, dev=2, balance=2)),
    ("同上｜轻掩体", dict(lethal=5, dev=2, balance=2, in_cover=True)),
    ("★瞄准+bal2+中子过载 全家桶｜无掩体", dict(lethal=5, dev=2, balance=2, crit_d3='retention')),
    ("全家桶｜轻掩体", dict(lethal=5, dev=2, balance=2, crit_d3='retention', in_cover=True)),
    ("领袖版+重投(bal1)", dict(dev=2, balance=1)),
    ("领袖版+重投+过载", dict(dev=2, balance=1, crit_d3='retention')),
    ("标准档+重投(bal1)", dict(dev=2, balance=1)),
]:
    row(lbl, shoot_dist(4, 3 if "瞄准" in lbl or "领袖" in lbl else 4,
                        4 if "瞄准" in lbl or "标准" in lbl else 3,
                        4 if "瞄准" in lbl or "标准" in lbl else 3, S3, **kw))

print()
print("== 三跑层（2026-11-02三跑：中子充能逐字补录——用户指出漏穿1/漏碎片DOT）==")
print('# NEUTRON CHARGE逐字："Whenever a friendly VESPID STINGWING operative moves or uses FLY,')
print('#   its neutron weapons have the Piercing 1 weapon rule until the end of the turning point."')
print('#   =本TP动过/飞过→全系中子武器穿1至TP末（飞行队事实常驻；静态射手无）')
print('# NEUTRON FRAGMENT逐字：目标存活+结算过攻骰→挂标；每激活每枚D3(逐枚掷)；无移除条款可叠（轨道枪限定）')
for lbl, A, h, dn, dc, kw in [
    ("瞄准+穿1｜无掩体", 4,3,4,4, dict(lethal=5,dev=2,pierce=1)),
    ("瞄准+穿1｜轻掩体", 4,3,4,4, dict(lethal=5,dev=2,pierce=1,in_cover=True)),
    ("瞄准+穿1+bal2｜无掩体", 4,3,4,4, dict(lethal=5,dev=2,pierce=1,balance=2)),
    ("★全家桶=穿1+bal2+过载｜无掩体", 4,3,4,4, dict(lethal=5,dev=2,pierce=1,balance=2,crit_d3='retention')),
    ("全家桶｜轻掩体", 4,3,4,4, dict(lethal=5,dev=2,pierce=1,balance=2,crit_d3='retention',in_cover=True)),
    ("标准档+穿1", 4,4,4,4, dict(dev=2,pierce=1)),
    ("领袖版+穿1", 4,3,3,3, dict(dev=2,pierce=1)),
    ("战士+穿1+精准1+重投", 4,4,3,3, dict(dev=2,pierce=1,auto_norm=1,balance=1)),
    ("中子手雷+穿1+饱和", 4,4,3,3, dict(dev=2,pierce=1,saturate=True)),
]:
    row(lbl, shoot_dist(A,h,dn,dc,S3,**kw))
print("# 碎片DOT窗口(场景层,仅轨道枪)：+1枚×2激活=均+4直接伤(不吃甲)；可叠、无移除=死亡时钟")
