# 官方比对：celestian-insidiants（Celestian Insidiants 神圣密探）

官方档：`kt_data/official/celestian-insidiants.txt`（eng_02-12_kt_team_rules_celestian_insidiants…，pdf 14 页，last-modified 2026-11-26，含 ERRATA NOVEMBER '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES）
数据集：`kt_data/teams/celestian-insidiants.json`（source=merged，8 特工）

## 一行结论
比对条目数：约 88（8 特工全部武器 19 行/属性/能力 17 条＋4 阵营规则＋8 计谋＋4 装备＋12 令牌＋1 问答＋2 条勘误核验）｜数值不一致：0｜名单缺失：0（双向）｜文本滞后：0｜措辞差异：6（其中 1 处断词已覆盖）

## 武器面板小计：一致（8/8 特工、19/19 行；多档位：Hand flamer standard/deluge、Blessed sword & praesidium protectiva defensive/offensive 两档；星号脚注 Anti-PSYKER*、Shield* 均有脚注文本）

## 明细

### 特工属性（8/8 一致）
Superior 3/6"/3+/10/⌀32mm；Abjuror 2/6"/2+/11/⌀32mm；其余 6 人 2/6"/3+/9/⌀32mm（官方 RAW 14-19、32-38、48-53、63-69、86-92、93-98、153-158、186-191 等）。

### 武器面板逐件核对（19 行全一致）
Inferno pistol 4 3+ 4/2 R3, Devastating 3, Piercing 2；Relic bolt pistol 4 3+ 3/5 R8, Lethal 5+；Relic condemnor stakethrower 4 3+ 2/2 Devastating 2, Lethal 5+, Piercing Crits 1, Silent, Anti-PSYKER*；Null mace 4 3+ 4/4 Shock, Anti-PSYKER*（×3）；Blessed sword & praesidium protectiva (defensive) 4 3+ 4/6 Shield*／(offensive) 4 3+ 4/6 Lethal 5+（官方武器名跨两行折行，数据集拼接正确）；Hand flamer (standard) 4 2+ 3/3 R6, Saturate, Torrent 1"；Hand flamer (deluge) 4 2+ 3/3 R4, Saturate, Seek Light, Torrent 0"*＋脚注；Virge of admonition 4 4+ 5/5 Brutal, Shock, Anti-PSYKER*；Voice of condemnation 5 3+ 1/1 R6, Seek, Stun；Staff of declamation 4 3+ 3/3 Shock；Bolt pistol 4 3+ 3/4 R8（×2）；Condemnor stakethrower 4 3+ 2/2 Devastating 1, Piercing Crits 1, Silent, Anti-PSYKER*（×2）；Blessed broadsword 4 3+ 4/6 Lethal 5+, Brutal；Gun butt 3 3+ 2/3。官方有而数据集无：无；反向：无。

### 已覆盖（1 条替换）
- faction_rules[2] Weapons of the Witch Hunters：数据集连字符断词 "Anti- PSYKER"、脚注星号空格 "* Anti-PSYKER"、bullet 写作 "-" → 按官方逐字替换整段（含续卡段 "Some weapons…*Anti-PSYKER:…"，RAW 246-263＋335-339）。

### 记录（不覆盖）
1. Hand flamer (standard) 官方文本流英寸标记为弯引号字符 "Range 6”, Saturate, Torrent 1”"（RAW 72，字体伪迹；渲染为 6"/1"），数据集数值正确。
2. Hand flamer (deluge) 官方脚注记号为上标数字 "Torrent 0"1"（RAW 73、脚注 RAW 80-84），数据集用 "Torrent 0\" *"＋匿名 note 条目收录脚注全文（内容逐字一致）——脚注记号风格差异。
3. FR[1] Benedictions：官方为 "BENEDICTION | EFFECT" 表（Ardour/Wrath/Restoration/Exigence 四行，RAW 216-239）；数据集表格连排一行，四个条目内容逐字一致（干净连排，同 mandrakes SHRIEK-THAT-KILLS 款，不覆盖）。
4. FR[3] Inspiration、Camo Cloak 类 bullet 展平（官方 RAW 348-353）；武器 rules 数组星号 "Anti-PSYKER *"/"Shield *"（官方紧贴）——数组不可覆盖。
5. NULLIFYING RITUAL 已含 "Nullification tokens in the marker/token guide are numbered…" 句（RAW 122-124）✓。

### 计谋/装备/令牌
- 4 战略（SUSPECT & ELIMINATE、SUFFERING & SACRIFICE、WRATHFUL DETERMINATION、HOLY RESILIENCE）＋4 交火（GLORY TO THE MARTYRS、UNSHAKEABLE PURSUIT、FAITH & FURY、FERVENT HATE）文本与 fluff 一致。
- 4 装备（PSYK-OUT GRENADES、SAINTLY RELICS、VOCIFERA MORTIS、AUTO-FLAGELLATOR）正文一致；SAINTLY RELICS 已含 ERRATA NOVEMBER '26 改文末句 ✓。
- 12 令牌（Psyk-Out Grenades token、Vocifera Mortis token、Saintly Relics token、Inspiring token、Suspicion token、Zealous Ultimatum token、Holy Defender token、Ardour Benediction token、Nullification token、Inspirational Pyre token、Holy Example token、Wrath Benediction token）与官方两段 MARKER/TOKEN GUIDE（RAW 303-334）双向一致。

### ERRATA/RULES COMMENTARY
- ERRATA NOVEMBER '26：SAINTLY RELICS 末句改文——正文与数据集均已体现 ✓。
- PREVIOUS ERRATAS：SPEAK OF HER DEEDS 末句改文（"excluding Exigence"）✓ 正文与数据集一致。
- PREVIOUS RULES COMMENTARIES 1 条问答（3” 内 PSYCHIC 规则不可选）→ 覆盖层 append 至 faq（数据集原为空）。官方原文 "Weapons of the Witch Hunter faction rule"（单数 Hunter）与规则名不一致，系官方原文如此，逐字保留并记录。
