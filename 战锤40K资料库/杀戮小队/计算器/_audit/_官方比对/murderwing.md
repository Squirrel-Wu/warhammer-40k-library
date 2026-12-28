# 官方比对：murderwing（Murderwing 谋杀之翼）

官方档：`kt_data/official/murderwing.txt`（eng_02-12_kill_team_team_rules_murderwing…，pdf 18 页，last-modified 2026-11-27，含 ERRATA NOVEMBER '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES、DESIGNER'S COMMENTARY）
数据集：`kt_data/teams/murderwing.json`（source=merged，9 特工）

## 一行结论
比对条目数：约 72（9 特工全量＋3 阵营规则＋8 计谋＋4 装备＋5 令牌＋4 问答）｜数值不一致：0（含 11 月平衡改动的 Jump Pack 冲锋上限 7\"，数据集已是 7\"）｜名单缺失：0｜文本滞后：1（Slice the Veil，已覆盖）｜措辞差异：6（Astartes 导语错误已覆盖；其余记录）

## 武器面板小计：一致（9/9 特工；多档位：Plasma pistol/gun standard/supercharge）

## 已知点核实：11 月平衡板改动
- ERRATA NOVEMBER '26 仅一条：JUMP PACK 冲锋时 BOOST 移动上限 6\"→**7\"**（RAW 583-587）。数据集 fr[0] 已是“cannot exceed 7\"”→ 数值已是现行 ✓（措辞“cannot exceed”与官方“cannot be higher than”略异，含义同）。
- 另发现数据集未跟上的现行正文修订：Warp Talon **Slice the Veil**（详见滞后条）。

## 文本滞后（已覆盖）：Slice the Veil
- 数据集（两转录源同）：第二段为“…during that activation **you cannot spend more than 2AP** for it and it cannot use more than 4\" of move distance.”，且缺“Until the Ready step of the next Strategy phase, this operative is obscured to operatives more than 3\" from it.”。
- 现行正文（RAW 228-230）：“…during that activation **it cannot perform more than two actions** and cannot use more than 4\" of move distance. **Until the Ready step of the next Strategy phase, this operative is obscured to operatives more than 3\" from it.**”——2AP 限制已改为“两动作”限制并新增潜行句（PREVIOUS ERRATAS RAW 602-609 记录的是旧 2AP 版本；DESIGNER'S COMMENTARY RAW 872-873 亦确认潜行句为现行）。
- 处理：覆盖层新增 1 条替换 operatives[8].abilities[0].text.en（note 记 name.en=Murderwing Warp Talon / Slice the Veil）。

## 明细

### 特工属性（9/9 一致）
Chaos Lord 3/6"/3+/15/⌀40mm；其余 8 人 3/6"/3+/14/⌀32mm。

### 武器面板逐件核对
- 全一致：Bolt pistol 4 3+ 3/4 R8；Plasma pistol (standard) 4 3+ 3/5 R8 Piercing 1；(supercharge) 4 3+ 4/5 + Hot, Lethal 5+；Lightning claw 5 3+ 4/5 Lethal 5+, Rending；Power fist 4 3+ 5/7 Brutal, Shock；Power weapon 5 3+ 4/6 Lethal 5+；Relic lightning claws 5 3+ 4/6 Ceaseless, Lethal 5+, Rending；Mutated claws 5 3+ 4/5 Rending；Great chainaxe 5 4+ 5/7 Brutal；Chainsword 5 3+ 4/5；Lightning claws (Warp Talon) 5 3+ 4/5 Ceaseless, Lethal 5+, Rending；Flamer 4 2+ 3/3 R8 Saturate, Torrent 2"；Meltagun 4 3+ 6/3 R6 Devastating 4, Piercing 2；Plasma gun (standard) 4 3+ 4/6；(supercharge) 4 3+ 5/6；Fists 4 3+ 3/4。

### 能力/动作（双向一致，除滞后条）
Path to Damnation、Boons of Damnation（含勘误“you can inflict…”）、Chaos Champion、Path to Glory、Frenzied Attack、SNATCH、Horrifying Dismemberment、Pinned Prey、STRIKE FROM ABOVE、Thrill of Flight、Modified Vox-casters、SHRIEK 逐字一致。

### 历史勘误差异（判定已废止，不覆盖，不记滞后）
- CARVING BLOW：PREVIOUS ERRATAS（RAW 593-601）条件段含“For the purposes of action restrictions and the Astartes faction rule, this action is treated as a Fight action.”；现行正文（RAW 103-108）与数据集均无。Wahapedia 现行转录亦无（grep 验证）→ 判定废止。

### 措辞差异（不覆盖）
1. faction_rules[2]（Astartes）首段误植 BOOST ACTIONS 导语“Murderwings are experts in aerial combat…”——官方 ASTARTES 导语为“These genetically modified superhumans are made for one purpose: war.”（RAW 338-339）→ **已覆盖**（替换 fr[2].text.en 为官方逐字全文）。
2. fr[0] Jump Pack：数据集“bounding, jetassisted leaps”丢连字符（官方“jet-assisted”，RAW 262-263）；“cannot exceed 7\"”vs 官方“cannot be higher than 7\"”（含义同）。fr[0]/fr[1] 文本还并入了官方示例卡文字（RAW 329-334、349-356，属官方内容，位置不同，保留并记录）。
3. fr[1] Boost Actions：数据集“BOOST ZONE s.”词中空格（官方“BOOST ZONEs”，RAW 382）。
4. CARVING BLOW：数据集“Slice From Above action”大小写（官方“Slice from Above”，RAW 105）。
5. Thrill of Flight 数据集末句缺句号（官方 RAW 151）；Modified Vox-casters 数据集末句缺句号（官方 RAW 212）。
6. INSTIL FEAR 正文缺句号（官方 RAW 475）；PREDATORS ABOVE/CULL THE WEAK/MURDEROUS DESCENT 的 fluff 末缺句号（官方 RAW 427/398/439）；CULL THE WEAK/MURDEROUS DESCENT 正文“activation / counteraction”斜杠两侧空格（官方“activation/counteraction”）。

### 问答（已覆盖 4 条）
- PREVIOUS RULES COMMENTARIES 4 条（Malicious Narcissism 对手连续激活时不可插队；Wings of Darkness 不可用于出亚空间激活；Snatch “不能更远”=X\" 内同位或更近；Long Forgotten Honour 免费 Fall Back 被阻止不退 CP）→ 覆盖层新增 4 条 append 至 faq。

### 计谋/装备/令牌
- 4 战略（PREDATORS ABOVE、CULL THE WEAK、NIGHTMARE ON HIGH、INSTIL FEAR）＋4 交火（MALICIOUS NARCISSISM、MURDEROUS DESCENT、LONG FORGOTTEN HONOUR、WINGS OF DARKNESS）＋4 装备（BLADEFINS＝SLICE FROM ABOVE 1AP、CLAWED ARMOUR＝CLAWED CHARGE 0AP、WARP FUEL、VOX-CASTERS＝VOX-CRY 1AP）名单双向一致、正文一致；MALICIOUS NARCISSISM/MURDEROUS DESCENT/VOX-CRY 的勘误改文均已并入正文且数据集一致 ✓。
- 5 令牌（Damnation Points、Warp marker、Challenge Token、Warp Fuel token、Vox-casters token）与官方 MARKER/TOKEN GUIDE（RAW 410-421）双向一致。
