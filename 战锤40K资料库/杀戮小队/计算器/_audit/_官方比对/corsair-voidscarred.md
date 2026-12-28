# 官方比对：corsair-voidscarred（Corsair Voidscarred 空痕私掠者）

官方档：`kt_data/official/corsair-voidscarred.txt`（eng_28-01_kill_team_team_rules_corsair_voidscarred…，pdf 15 页，last-modified 2026-01-26，含 ERRATA JANUARY '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES）
数据集：`kt_data/teams/corsair-voidscarred.json`（source=merged，11 特工）

## 一行结论
比对条目数：约 92（11 特工全部武器 38 行/属性/能力 19 条＋2 阵营规则＋8 计谋＋4 装备＋6 令牌＋1 问答＋8 条勘误核验）｜数值不一致：0｜名单缺失：0（双向）｜文本滞后：0｜措辞差异：5（其中 1 处词中断裂已覆盖）

## 武器面板小计：一致（11/11 特工、38/38 行；多档位：Ranger long rifle mobile/stationary、Shuriken cannon focused/sweeping；Lightning strike 的 WR 官方即为 “PSYCHIC, 2\" Devastating 2”（“2\” Devastating 2” 为带距离的 Devastating 写法，数据集逐字保留））

## 明细

### 特工属性（11/11 一致）
Felarch 2/7"/4+/9/⌀28mm；其余 10 人 2/7"/4+/8/⌀28mm（官方 RAW 20-25、34-39、59-64、73-77、91-96、108-112、130-135、146-151、173-178、228-233、257-262）。

### 武器面板逐件核对（38 行全一致）
Neuro disruptor 4 3+ 4/5 R8, Piercing 1, Stun；Shuriken pistol 4 3+ 3/4 R8, Rending（×10）；Shuriken rifle 4 3+ 3/4 Rending；Power weapon 4 3+ 4/6 Lethal 5+（×4）；Ranger long rifle (mobile) 4 3+ 3/4；(stationary) 4 2+ 3/3 Devastating 3, Heavy, Silent；Fists 3 3+ 2/3；Blaster 4 3+ 4/5 Piercing 2；Shredder 4 3+ 4/5 Rending, Torrent 2"；Shuriken cannon (focused) 5 3+ 4/5 Heavy (Dash only), Rending；(sweeping) 4 3+ 4/5 Heavy (Dash only), Rending, Torrent 1"；Wraithcannon 4 3+ 6/3 Devastating 4, Heavy (Dash only), Piercing 2；Faolchú 4 3+ 1/2 Rending, Saturate, Seek Light, Silent；Dual power weapons 4 3+ 4/6 Ceaseless, Lethal 5+；Throwing blades 4 3+ 2/4 R6, Silent；Hekatarii blades 4 3+ 3/5 Ceaseless, Lethal 5+；Fusion pistol 4 3+ 5/3 R3, Devastating 3, Piercing 2；Freezing grasp 4 3+ 1/2 PSYCHIC, Severe, Silent, Stun；Lightning strike 4 3+ 4/3 PSYCHIC, 2" Devastating 2；Witch staff 4 3+ 3/5 PSYCHIC, Shock。官方有而数据集无：无；反向：无。

### 能力/动作（双向一致）
Camo Cloak（bullet 展平，记录）、Veteran Raider、One Step Ahead（见下）、Faolchú's Bond、Erudite Hunter、Blademaster、Bladed Stance、Blink Pack、Slicing Attack、SOUL CHANNEL、SOUL HEAL、Quick on the Trigger、PISTOL BARRAGE、Prowling Raiders、WARP FOLD、WARDING SHIELD——名单双向一致，正文一致（除上述格式差）。

### 已覆盖（1 条替换）
- OPPORTUNISTIC FIGHTERS（ploys.firefight[0]）：官方 "Use this firefight ploy when an enemy operative performs the Fall Back action…"（RAW 396-400）；数据集 "fire fight"（词中断裂）→ 替换。

### One Step Ahead 空格差（不覆盖，记录）
官方 PDF 文本流在句号后丢空格："you can use this rule.If you do…"、"…can still be targeted).After you perform…"（RAW 52、55）；数据集补了空格（与渲染版式一致）。此为抽取伪迹，数据集正确，不覆盖。

### 计谋/装备/令牌
- 4 战略（PLUNDERERS、PIRATICAL PROFITEERS、MOBILE ENGAGEMENT、OUTCASTS）＋4 交火（OPPORTUNISTIC FIGHTERS、LIGHT FINGERS、CAPRICIOUS FLIGHT、CONTEMPTUOUS ADVENTURER）文本与 fluff 一致（除覆盖条）；CAPRICIOUS FLIGHT 已含勘误句 "before or after it performs an action" ✓。
- 2 阵营规则（RIFLES、AELDARI RAIDERS）逐字一致；4 装备（DIUTURNAL MANTLES、MISTFIELD、RUNES OF GUIDANCE、STAR CHARTS）逐字一致。
- 6 令牌（Erudite Hunter token、Warding Shield token、Mistfield token、Faolchú's Bond token、One Step Ahead token、Runes of Guidance token）与 MARKER/TOKEN GUIDE（RAW 342-345）双向一致。

### ERRATA/RULES COMMENTARY
- ERRATA JANUARY '26：BLINK PACK 删除末句 "This operative cannot warp jump during the same activation…"——正文（RAW 140-143）与数据集均无该句 ✓。
- PREVIOUS ERRATAS 7 条均已并入正文且数据集一致（CAPRICIOUS FLIGHT 首句、ONE STEP AHEAD 删词、ERUDITE HUNTER 删词、PISTOL BARRAGE 条件、SLICING ATTACK 增句、WARDING SHIELD 改句）。
- **正文与勘误史矛盾（以现行正文为准，数据集一致，记录备查）**：FAOLCHÚ'S BOND——PREVIOUS ERRATAS（RAW 494-499）所载改文含 "it hasn't used its Faolchú ranged weapon during this turning point"，现行正文（RAW 82-83）与数据集均为 "if it's ready, in the Resolve Attack Dice step…"（无该短语）。按红线以正文为准，数据集无滞后。
- PREVIOUS RULES COMMENTARIES 1 条问答（STARSTORM DUELLIST Guard×Quick on the Trigger）→ 覆盖层 append 至 faq（数据集原为空）。
