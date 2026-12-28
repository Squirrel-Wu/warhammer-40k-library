# 官方比对：imperial-navy-breacher（Imperial Navy Breacher 帝国海军突入小队）

官方档：`kt_data/official/imperial-navy-breacher.txt`（eng_02-12_kill_team_team_rules_imperial_navy_breachers…，pdf 17 页，last-modified 2026-11-27，含 ERRATA NOVEMBER '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES）
数据集：`kt_data/teams/imperial-navy-breacher.json`（source=merged，11 特工）。重点核查伴随单位 C.A.T. Unit、Gheistskull 是否独立成特工：数据集二者均为独立特工（op[3]/op[5]），无并条残留。

## 一行结论
比对条目数：约 70（11 特工全量＋2 阵营规则＋8 计谋＋4 装备＋11 令牌＋1 问答）｜数值不一致：0｜名单缺失：0｜文本滞后：0（2 条历史勘误差异，判定已废止）｜措辞差异：3（1 条问答缺失已覆盖）

## 武器面板小计：一致（9/11 特工有武器表，全部一致；C.A.T. Unit、Gheistskull 官方即无武器表，数据集同为空 ✓）

## 明细

### 特工属性（11/11 一致）
Sergeant-At-Arms 2/6"/4+/9/⌀25mm；Armsman/Axejack/Grenadier/Hatchcutter/Surveyor/Void-Jammer 2/6"/4+/8/⌀25mm；Endurant 2/4"/2+/11/⌀28mm（含勘误 W11）；Gunner 2/6"/4+/9/⌀28mm（含勘误 W9）；C.A.T. Unit/Gheistskull 2/8"/5+/5/⌀25mm。

### 武器面板逐件核对
- Sergeant-At-Arms：Bolt pistol 4 4+ 3/4 R8；Heirloom autopistol 4 3+ 2/4 R8 Lethal 5+；Navis shotgun (close) 4 3+ 3/3 R6；(long) 4 5+ 1/2；Chainsword 4 3+ 4/5；Navis hatchet 3 4+ 3/4；Power weapon 4 3+ 4/6 Lethal 5+ —— 全一致。
- Axejack/Hatchcutter：Autopistol 4 4+ 2/3 R8；Power weapon/Chainfist 4 3+ 4/6 L5+、4 4+ 5/6 Brutal, Rending —— 一致。
- Endurant：Navis heavy shotgun (close) 4 3+ 3/3 R6 Relentless；(long) 4 5+ 1/2 Relentless；Shield bash 3 4+ 1/2 Brutal, Shield*（数据集 Shield *，归一同）—— 一致。
- Gunner：Meltagun 4 4+ 6/3；Navis las-volley (focused) 5 4+ 4/5 Heavy (Dash only), Rending；(sweeping) 4 4+ 4/5 + Torrent 1"；Plasma gun (standard) 4 4+ 4/6；(supercharge) 4 4+ 5/6；Gun butt 3 4+ 2/3 —— 一致。
- Grenadier：Demolition charge 4 3+ 4/6 R3 Blast 2", Heavy (Reposition only), Limited 1, Piercing 1, Saturate —— 一致。
- Void-Jammer：Gheistskull detonator 4 3+ 3/4 Blast 1", Lethal 4+, Limited 1, Silent, Stun, Detonate*（含勘误 Lethal 4+，数据集已是 4+）—— 一致。
- 官方有数据集无（反向）：无。

### 能力/动作（双向一致）
Command Breach（含勘误全文）、Group Activation（含“Ignore this rule when you are using the Breach and Clear faction rule.”）、Emboldened、Machine（C.A.T. 六条/Gheistskull 五条子弹逐字，含勘误 Conceal-in-cover 条）、Expendable（C.A.T./Gheistskull）、SPOT、BOOST（含勘误 4" 文本）、Breachwall、*Shield、Disengage、WELD SHUT、BREACH POINT、WAYFIND、REMOTE CONTROL、*Detonate、INTERFERENCE PULSE 文本均与官方一致。

### 计谋/装备
- 4 战略（ATTACK ORDER、DEFENCE ORDER、CLOSE ASSAULT、BRACE FOR COUNTERATTACK）＋4 交火（OVERWHELM TARGET、BLITZ、LOCK IT DOWN、DECK HAND）＋4 装备（REBREATHERS、SLUGS、COMBAT STIMMS、SYSTEM OVERRIDE DEVICE）正文一致；ERRATA NOVEMBER '26（SYSTEM OVERRIDE DEVICE 改文）已并入正文且数据集一致 ✓。

### 问答（已覆盖）
- PREVIOUS RULES COMMENTARIES 1 条（Breach and Clear 第二人选＋Overwhelm Target）未入数据集 → 覆盖层新增 1 条 append 至 faq。

### 历史勘误差异（判定已废止，不覆盖，不记滞后）
- DECK HAND：PREVIOUS ERRATAS（RAW 608-615）含“…before or after it performs an action **if it has an APL stat of 1 or 2**.”；现行正文（RAW 537-547）无此限制。两转录源（含 Wahapedia）亦无 → 判定该勘误文本已被后续修订废止，现行正文为准。
- OVERWHELM TARGET：PREVIOUS ERRATAS（RAW 616-622）含“**Select one of those friendly IMPERIAL NAVY BREACHER operatives.**”；现行正文（RAW 503-507）无此句。同上判定。
- 证据：kt_data/wahapedia/teams/imperial-navy-breacher.json 现行转录与正文一致（grep 验证），说明站点也已按现行正文转录。

### 措辞差异（不覆盖）
- ATTACK ORDER 数据集末句缺句号（官方 RAW 453 “during the same Strategy phase.”）。
- Grenadier 能力缺括注 “(see universal equipment)”（官方 RAW 209）——跨引用括注，无含义差异；对比 pathfinders 的 Grenadier Specialist 数据集有该括注。
- Expendable（C.A.T. Unit）数据集 “escape/survives/ is incapacitated” 多一个空格（RAW 78-79）；空白归一后同。

### 令牌
- 11 令牌与官方 MARKER/TOKEN GUIDE（RAW 416-439）双向一致。
