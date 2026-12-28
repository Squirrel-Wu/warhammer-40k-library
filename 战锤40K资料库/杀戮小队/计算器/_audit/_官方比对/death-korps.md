# 官方比对：death-korps（Death Korps 死亡军团）

官方档：`kt_data/official/death-korps.txt`（eng_29-04_kill_team_team_rules_death_korps…，pdf 15 页，last-modified 2026-04-28，含 ERRATA APRIL '26 与 PREVIOUS ERRATAS）
数据集：`kt_data/teams/death-korps.json`（source=merged，12 特工）；已有覆盖层 1 条（Relay Orders 追加）已核对与官方一致并已生效于数据集。

## 一行结论
比对条目数：约 78（12 特工全量武器/属性/能力＋1 阵营规则含 4 命令＋8 计谋＋4 装备＋10 令牌）｜数值不一致：1（无法覆盖）｜名单缺失：0｜文本滞后：0｜措辞差异：2（其一已覆盖）

## 武器面板小计：一致（12/12 特工；多档位：Plasma pistol standard/supercharge、Grenade launcher frag/krak、Plasma gun standard/supercharge、Long-las concealed/mobile/stationary）

## 明细

### 特工属性（12/12 一致）
Watchmaster 2/6"/5+/8/⌀25mm；其余 11 人 2/6"/5+/7/⌀25mm（官方 RAW 16-263、LAYOUT 798-1050）。

### 武器面板逐件核对
- RAW 抽取流把 WATCHMASTER 与 CONFIDANT 两张卡的武器表交错（RAW 22-28 表 A＝Confidant：Bolt pistol/Boltgun/Lasgun/Relic laspistol 均 4+、Bayonet 3 4+、Chainsword 4 4+；RAW 41-49 表 B＝Watchmaster：Bolt pistol/Boltgun 3+、Plasma pistol 双档、Relic laspistol 3+、Bayonet/Chainsword 3+、Power weapon 4 3+ 4/6 Lethal 5+）。经 LAYOUT 段（803-809＝表 B 归 Watchmaster、887-894＝表 A 归 Confidant）互校，与数据集归属一致。
- 其余全一致：Flamer 4 2+ 3/3 Range 8", Saturate, Torrent 2"；Grenade launcher (frag) 4 4+ 2/4 Blast 2"；（krak）4 4+ 4/5 Piercing 1；Meltagun 4 4+ 6/3 Range 6", Devastating 4, Piercing 2；Plasma gun (standard) 4 4+ 4/6 Piercing 1；（supercharge）4 4+ 5/6 Hot, Lethal 5+, Piercing 1；Trench club 4 3+ 3/3 Shock；Remote detonator 4 2+ 5/6 Heavy (Dash only), Limited 1, Piercing 1, Silent, Detonate*；Mortar barrage 4 4+ 3/5 Blast 2", Heavy (Dash only), Silent；Long-las 三档；Bionic arm 3 4+ 4/5；Lasgun 4 4+ 2/3；Bayonet 3 4+ 2/3。
- 官方有数据集无（或反向）：无。HAND AXES 装备自带武器 Hand axe 3 4+ 3/4 属装备文本（见下）。

### 能力/动作
- 名单双向一致：Watchmaster（Adaptive Orders、Bring it Down!）、Confidant（Second in Command、Directive）、Bruiser、Medic（Medic!、MEDIKIT）、Sapper（Mine Layer、* Detonate）、Sniper（* Concealed Position）、Spotter（SPOT）、Trooper（Group Activation）、Veteran（Veteran Guardsman、Bionics）、Vox-Operator（SIGNAL、Relay Orders）、Zealot（The Emperor Protects、Uplifting Primer）。
- 文本与官方一致；*Detonate 官方 RAW 176-180 句号后缺空格（如 target.Instead）为抽取痕迹，LAYOUT 975-979 有空格，数据集与之逐字同。

### 数值不一致 N1（无法覆盖，记录）
- Vox-Operator 的 SIGNAL 独特动作 ap_cost=null，官方为 **1AP**（RAW 219、LAYOUT 1051 附近）。pathfinders 的同名动作在数据集为 1AP，此处两源均未给出。覆盖层格式仅支持 *.text.en 替换与数组追加，ap_cost 字段无法修，记于此待数据层工具处理。数据集位置：operatives[10].abilities[0].ap_cost（name.en=SIGNAL）。

### 计谋/装备
- 4 战略＋4 交火计谋逐字一致（SIEGE WARFARE/CLEAR THE LINE/IN DEATH, ATONEMENT 等已含历次勘误更新文本）；4 阵营装备中 CHRONOMETER/COMM-BEADS/GAS BOMBARDMENT 逐字一致。

### 措辞差异 W1（已覆盖）：HAND AXES 表格展平
- 数据集：“Friendly DEATH KORPS operatives have the following melee weapon: Hand axe NAME ATK HIT DMG Hand axe 3 4+ 3/4”（重复行名）。
- 官方：引导句＋表头 NAME ATK HIT DMG＋一行 Hand axe 3 4+ 3/4（RAW 510-513）。
- 处理：覆盖层新增 1 条（equipment.faction[2].text.en），official_text 保留表头、去重复行名。

### 措辞差异 W2（不覆盖）
- 官方阵营规则含引导句“GUARDSMEN ORDERS OPTIONS ARE PRESENTED ON THEIR OWN CARDS”（RAW 284-285），数据集无——版式引导语，无规则含义。Medic! 勘误记录与正文差一个 then（RAW 560 vs RAW 124），纯措辞（与 pathfinders 同类）。

### ERRATA/RULES COMMENTARY
- ERRATA APRIL '26（SPOT 第三句）已并入正文且数据集一致 ✓；PREVIOUS ERRATAS 全部已并入正文且数据集一致（Bruiser 附加句、Detonate 近战规则句、Bring it Down! 新增、IN DEATH ATONEMENT、三条命令改文、SIEGE/CLEAR THE LINE 改文）✓。
- 本 PDF 无 RULES COMMENTARY 问答节；faq=[] 正确。

### 令牌
- 10 令牌双向一致（Remote Detonator、Spot、Medic、Move Move Move、Dig In、Mine marker、Bruiser、Take Aim、Fix Bayonets、Gas marker，RAW 382-393）。

### 其他
- archetypes Seek & Destroy/Security ✓（官方 ARCHETYPES: SECURITY, SEEK & DESTROY）。
