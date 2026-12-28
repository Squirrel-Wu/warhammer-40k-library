# 官方比对：mandrakes（Mandrakes 阴魇）

官方档：`kt_data/official/mandrakes.txt`（eng_02-12_kill_team_team_rules_mandrakes…，pdf 15 页，last-modified 2026-11-27，含 ERRATA NOVEMBER '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES）
数据集：`kt_data/teams/mandrakes.json`（source=merged，6 特工）

## 一行结论
比对条目数：约 82（6 特工全部武器 14 件/属性/能力 15 条＋4 阵营规则＋8 计谋＋4 装备＋10 令牌＋5 问答＋8 条勘误核验）｜数值不一致：0｜名单缺失：0（双向）｜文本滞后：1（Soulstrike 设计注末句，已覆盖）｜措辞差异：6（其中 2 处文本错误已覆盖）

## 武器面板小计：一致（6/6 特工、14/14 件＋装备 Bone dart；多档位：Balesurge blast/burn；星号脚注 Soulstrike* 有脚注文本；Horrifying scream 的 WR 官方两行折行 Range 6", Devastating 2, Seek Light, / Stun, Soulstrike*，数据集与全行一致）

## 明细

### 特工属性（6/6 一致）
Nightfiend 2/7"/5+/9/⌀28mm；其余 5 人 2/7"/5+/8/⌀28mm（官方 RAW 15-22、39-46、65-72、81-86、93-98、110-115、128-135、147-154、164-171；LAYOUT 632-660 等）。

### 武器面板逐件核对（14 件全一致）
Balesurge (blast) 5 3+ 3/4 Blast 2", Soulstrike*；(burn) 5 3+ 3/4 Lethal 5+, Soulstrike*；Glimmersteel blade 4 3+ 4/5 Lethal 5+；Baleblast 4 3+ 3/4 Soulstrike*（×5）；Baleblade 4 3+ 5/6 Brutal, Lethal 5+；Huskblade 5 3+ 4/6 Lethal 5+, Shock；Horrifying scream 5 2+ 2/2 R6, Devastating 2, Seek Light, Stun, Soulstrike*。装备 BONE DARTS 面板 Bone dart 4 3+ 2/4 WR Range 6", Rending, Silent ✓（数值一致，文本冗余见下）。官方有而数据集无：无；反向：无。

### 能力/动作（双向一致，除覆盖条）
Balefire、WREATHE IN BALEFIRE、Soul Harvest、Part Collector、Harrowing Whispers、Oubliex、Haunting Focus（含勘误句 ✓）、PAREIDOLIC PROJECTION（勘误删除句不在 ✓）、Shadow Portal（见覆盖条）、WEAVE DARKNESS、Shadow Warrior——名单双向一致。

### 已覆盖（3 条替换）
1. **faction_rules[0] Soulstrike**：设计注末句官方现行正文 "If the operative doesn't have an APL stat (e.g. NEMESIS operatives), treat its APL stat as 4 for the purposes of these rules)."（RAW 242-244；ERRATA NOVEMBER '26 RAW 434-438 明确此句为新增）；数据集为旧写法 "For these rules, treat operatives without an APL stat, such as NEMESIS operatives, as having APL 4." → 覆盖层整段替换（另修 "* Soulstrike" 星号后空格）。
2. **operatives[4] Shadow Portal**：官方 "(this takes precedence over one operative once per turning point)"（RAW 143、LAYOUT 790）；数据集 "(taking precedence over …)"（丢 this）→ 替换。
3. **ploys.firefight[3] SHADOW'S BITE**：官方 "Use this firefight ploy when an enemy operative…"（RAW 395）；数据集 "Use this fire fight ploy"（词中断裂）→ 替换。
4. **equipment.faction[3] BONE DARTS**：官方表格 "NAME ATK HIT DMG / Bone dart 4 3+ 2/4 / WR / Range 6", Rending, Silent"（RAW 422-425）；数据集表头前多一个武器名 "Bone dart" → 替换（同 kommandos CHOPPAS/DYNAMITE/HARPOON 处理）。

### 计谋/装备/令牌
- 4 战略（CREEPING HORROR、GLOAMING SHROUD、BLADE IN THE DARK、INESCAPABLE NIGHTMARE）＋4 交火（SLITHER OUT OF SIGHT、SOUL FEAST、NOWHERE TO HIDE、SHADOW'S BITE）文本与 fluff 一致（除覆盖条）。
- 4 装备：CHAIN SNARE、SHADOW GLYPH、SOUL GEM、BONE DARTS 名单与正文一致（CHAIN SNARE 末句含勘误改文 ✓）；BONE DARTS 数据集表格连排带冗余武器名 "Bone dart"（同 kommandos CHOPPAS 款式）→ 已覆盖为官方逐字（含 WR 行），面板数值两边一致。
- 10 令牌双向一致；数据集名首字母大写（Token/Marker/Points）官方小写（token/marker/points）（RAW 282-296）——大小写差异，记录。

### 措辞差异（不覆盖，记录）
1. CHAIN SNARE：数据集 "activation / counteraction"（斜杠两侧空格），官方 "activation/counteraction"（RAW 358）。
2. FR[1] Shadow Passage、FR[3] Within Shadow 的 bullet 点在数据集展平丢失（官方 RAW 188-192、276-281）。
3. 武器 rules 数组星号写法 "Soulstrike *"（官方脚注星号紧贴 "Soulstrike*"）——数组不可覆盖。
4. 令牌名大小写（见上）。

### ERRATA/RULES COMMENTARY
- ERRATA NOVEMBER '26：SOULSTRIKE 设计注新增句——数据集未体现（旧写法），已覆盖为现行正文 ✓。
- PREVIOUS ERRATAS 8 条（SHADOW PASSAGE 首句、CHAIN SNARE 末句、SHADOW GLYPH 第二句、NOWHERE TO HIDE、HAUNTING FOCUS 第四句/末句、PAREIDOLIC PROJECTION 删句、HARROWING WHISPERS 括注）均已并入现行正文且数据集一致 ✓。
- PREVIOUS RULES COMMENTARIES 5 条问答 → 覆盖层 append 至 faq（数据集原为空）。
