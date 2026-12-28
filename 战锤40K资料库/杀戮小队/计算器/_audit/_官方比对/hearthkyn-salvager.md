# 官方比对：hearthkyn-salvager（Hearthkyn Salvagers 炉心打捞者）

官方档：`kt_data/official/hearthkyn-salvager.txt`（eng_29-04_kill_team_team_rules_hearthkyn_salvagers…，pdf 16 页，last-modified 2026-04-27，含 ERRATA APRIL '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES）
数据集：`kt_data/teams/hearthkyn-salvager.json`（source=merged，11 特工）

## 一行结论
比对条目数：约 55（11 特工全部武器/属性/能力＋1 阵营规则＋8 计谋＋4 装备＋12 令牌＋1 问答）｜数值不一致：1（KNUX SMASH 的 AP 费数据集缺失，见 R1）｜名单缺失：0｜文本滞后：0｜措辞差异：6

## 武器面板小计：一致（11/11 特工；多档位：HYLas rotary cannon focused/sweeping、L7 missile launcher blast/focused；星号脚注 Beam*、Force Impact* 以独立能力呈现且一致；同名武器在不同特工处数值差异均正确：Theyn 的 bolt pistol 3+/Bolt revolver 3+ 与其余特工 4+ 区分无误）

## 明细

### 特工属性（11/11 一致）
全部 2APL/3+豁免/⌀28mm；Theyn 伤 9，其余 8；Theyn/Kinlynk/Kognitâar/Lokâtr/Lugger/Warrior/Field Medic/Grenadier/Gunner 移动 5"，Dôzr 5"，Jump Pack Warrior 8"（勘误改 8"，数据集已是 8" ✓）（官方 RAW 15-20、32-38、50-56、82-86、98-102、115-121、131-137、146-149、160-167、180-184、217-223、231-236、256-263、274-279、288-293、304-310、321-328）。

### 武器面板逐件核对
- Theyn：Autoch-pattern bolt pistol 4 3+ 3/4 R8 Accurate 1；Autoch-pattern bolter 4 4+ 3/4 Accurate 1；Bolt revolver 4 3+ 3/5 R8；EtaCarn plasma pistol 4 4+ 3/5 R8 Piercing 1；Ion blaster 4 4+ 3/4 Piercing Crits 1；Ion pistol 4 3+ 3/4 R8 Piercing Crits 1；Concussion gauntlet 4 4+ 5/7 Brutal, Shock；Plasma weapon 4 3+ 4/6 Lethal 5+ ✓（RAW 41-48）。
- Dôzr：bolt pistol 4 4+ 3/4 R8 Accurate 1；Concussion knux 4 3+ 4/4 Ceaseless, Lethal 5+, Shock ✓（RAW 59-60）。
- Field Medic：Bolt revolver 4 4+ 3/5 R8；Plasma knife 4 4+ 3/5 Lethal 5+ ✓（RAW 22-23）。
- Grenadier：bolt pistol 4 4+；C8 HX charge 4 3+ 4/6 R4" Blast 1", Heavy (Reposition only), Limited 1, Piercing 1, Saturate；Fists 3 4+ 2/3 ✓（RAW 88-91）。
- Gunner：EtaCarn plasma beamer 4 4+ 5/6 Piercing 1, Beam*；HYLas auto rifle 4 4+ 4/5 Ceaseless, Rending；HYLas rotary cannon (focused) 5 4+ 4/5 Ceaseless, Heavy (Reposition only), Saturate；(sweeping) 4 4+ …Torrent 1"；L7 missile launcher (blast) 4 4+ 3/5 Blast 2"；(focused) 4 4+ 5/6 Piercing 1；Magna rail rifle 4 4+ 4/2 Devastating 3, Heavy (Dash only), Piercing 2；Fists ✓（RAW 105-113）。
- Jump Pack Warrior：bolt pistol 4 4+；Plasma weapon 4 3+ 4/6 Lethal 5+, Force Impact* ✓（RAW 150-151）。
- Kinlynk/Kognitâar/Lokâtr/Lugger/Warrior：Autoch-pattern bolter 4 4+ 3/4 Accurate 1；Ion blaster 4 4+ 3/4 Piercing Crits 1；Fists 3 4+ 2/3 ✓（RAW 207-209、282-284、295-297、313-315、206-208 等）。
- 官方无数据集缺的武器/档位，反向亦无。

### 能力/动作
- 名单双向一致：Eye of the Ancestors、Weavefield Crest、Brawler（三子弹点展平）、KNUX SMASH、Medic!、MEDIKIT 1AP、Grenadier、VÂYR-3 UTILITY GRENADE 1AP、*Beam（含示例句）、Jump Pack、*Force Impact、SIGNAL 1AP、SYSTEM JAM 1AP、Tactician、ACCELERATED APPRAISAL 1AP、SPOT 1AP（两效果展平）、PAN SPECTRAL SCAN 1AP、Well Supplied、I’ve Got It、Secure Salvage。
- **R1 元数据缺口（覆盖层不可修，记录）**：KNUX SMASH 官方为 1AP（RAW 70），数据集 ap_cost=null（其余 unique action 均带 ap）。
- 其余文本逐字一致（除 R3 措辞差异）。

### 阵营规则/计谋/装备（双向一致）
- GRUDGE 阵营规则三段 ✓（RAW 333-349）。
- 4 战略（NEED KEEPS、WROUGHT DEFENCE、TOIL EARNS、PROXIMATE FIREPOWER）＋4 交火（THE ANCESTORS ARE WATCHING、STURDY、WORTH IT、ENGAGE TO ACQUIRE）＋4 装备（PLASMA KNIVES、EXCAVATION TOOLS、CLIMBING RIGS、WRIT OF CLAIM）名单双向一致、正文与 fluff 一致（PLASMA KNIVES 的武器表展平：Plasma knife 3 4+ 3/5 Lethal 5+ ✓）。

### R3 措辞差异（不覆盖，记录）
1. Eye of the Ancestors：数据集“in the killzone.. Select”双句点，官方单句点（RAW 8）。
2. 武器名“Plasma Knife”（数据集）vs 官方“Plasma knife”（RAW 23、536）——名称字段，覆盖层不可修。
3. Grenadier（特工能力）：数据集缺括注“(see universal equipment)”（RAW 92）。
4. Jump Pack：数据集“unless it’s the CHARGE action”大写，官方“the Charge action”（RAW 157）。
5. EXCAVATION TOOLS：数据集“(taking precedence over…)”，官方“(this takes precedence over…)”（RAW 511-512）。
6. VÂYR-3 UTILITY GRENADE：数据集“completed, or at the end”多逗号（官方 RAW 141 无逗号）；令牌名大小写（官方 guide RAW 352-374，12 令牌集合双向一致）。

### ERRATA 核对
- ERRATA APRIL '26 三条均已并入正文与数据集 ✓（THE ANCESTORS ARE WATCHING、JUMP PACK WARRIOR Move 8"、WELL SUPPLIED）。
- PREVIOUS ERRATAS 12 条均已并入 ✓（GRUDGE、NEED KEEPS、PROXIMATE FIREPOWER、WROUGHT DEFENCE、MEDIC!（勘误版多“then”，正文无，数据集=正文，无实质差异）、WEAVEFIELD CREST、EYE OF THE ANCESTORS、BRAWLER、SIGNAL、TACTICIAN、CLIMBING RIGS、WRIT OF CLAIM）。

### 问答（已覆盖 1 条）
- PREVIOUS RULES COMMENTARIES 1 条：Knux Smash 移动敌特工经过“结束其动作”的标记（如 IRONBRAEK Hy-Pex Mines）且标记不在 Dôzr 控制范围内时，动作不结束 → 覆盖层 append ×1。

### 其他
- archetypes: Security/Recon ✓（RAW 377）；选军表（RAW 379-411、739-787）、特工简介（RAW 664-731）、*Beam 示意图文字（RAW 199-205）非比对范围。
- 数据集 note[1]（两源特工 ordinal 错位、按英文名重配）与本表无关，核对按名称逐一对上。
