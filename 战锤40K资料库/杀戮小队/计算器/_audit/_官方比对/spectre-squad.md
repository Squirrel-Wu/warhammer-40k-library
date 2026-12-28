# 官方比对：spectre-squad（Spectre Squad 幽灵小队）

官方档：`kt_data/official/spectre-squad.txt`（eng_28-10_kill_team_team_rules_spectre_squad…，pdf 15 页，last-modified 2026-10-22，含 RULES COMMENTARY AUGUST '26、PREVIOUS ERRATAS）
数据集：`kt_data/teams/spectre-squad.json`（source=merged，12 特工）

## 一行结论
比对条目数：约 70（12 特工全量＋2 阵营规则＋8 计谋＋4 装备＋10 令牌＋1 问答）｜数值不一致：0｜名单缺失：0｜文本滞后：0｜措辞差异：4（2 处实质文字损伤已覆盖＋纯括注/连字符记录）

## 武器面板小计：一致（11/12 特工有武器表，全部一致；Vox-Relay Beacon 官方即无武器表，数据集同为空 ✓）

## 明细

### 特工属性（12/12 一致）
Veteran Sergeant 2/6"/5+/9/⌀28mm；Vox-Relay Beacon 1/0"/5+/3/⌀25mm（APL 1、移动 0"，数据集正确）；其余 10 人 2/6"/5+/8/⌀28mm。

### 武器面板逐件核对
- 全一致：Scoped lascarbine 4 3+ 2/3 Lethal 5+, Rending；Lascarbine 4 3+ 2/3 Rending；Lasrifle 4 3+ 2/3 Heavy (Reposition only), Lethal 5+；Bionic arm 3 3+ 3/4；Gun butt 3 4+ 2/3；Laspistol 4 3+ 2/3 R8；Missile launcher (frag) 4 3+ 3/5 Blast 2", Heavy；(krak) 4 3+ 5/7 Heavy, Piercing 1；Meltagun 4 3+ 6/3 R6 Devastating 4, Piercing 2；Plasma gun (standard) 4 3+ 4/6；(supercharge) 4 3+ 5/6；Long-las 三档（concealed 含 Concealed Position*）；Autostubber (focused) 5 3+ 3/4 Heavy (Dash only)；(suppressive) 5 5+ 0/0 Heavy, Lethal 5+, Seek Light, Stun, Torrent 1"（DMG 0/0，数据集 n=0,c=0 正确）；(sweeping) 4 3+ 3/4 Heavy (Dash only), Torrent 1"；Fists 3 4+ 2/3。

### 能力/动作（双向一致）
ISSUE MISSION（0AP）、Pre-Deploy、Expendable（Beacon 特化版）、SIGNAL（两处）、Medic!、MEDIKIT（0AP）、Grenadier（“frag, krak, and smoke grenades”含顿号，与官方一致）、Melta Mine、Proximity Mine、Prepared Killzone、Scout Terrain、Weapons Team、Weapon Assist、LOAD WEAPON、*Concealed Position、Suppressive Fire、Cool-Headed 文本逐字一致。

### 实质文字损伤（已覆盖 2 条）
1. Scout Terrain：数据集“Terrain feature s within…”词中空格（官方 RAW 83 “Terrain features”）→ 覆盖修正。
2. SNIPER OVERWATCH：数据集武器表展平混入重复行名/散排表头（“Sniper Overwatch NAME ATK HIT DMG Sniper Overwatch 4 3+ 3/3 WR …”）→ 覆盖修正为官方引导句＋表头＋一行数据（RAW 519-523）。

### 计谋/装备
- 4 战略（DISAPPEAR、HIDDEN ENGAGEMENT、AMBUSHING VOLLEY、PATIENCE）＋4 交火（DODGE、SILENT KILLERS、SHARP REACTIONS、PREPARED DEFENCE）正文与 fluff 逐字一致；PREVIOUS ERRATAS（AMBUSHING VOLLEY 追加句、STARSHELL FLARE 末句）均已并入正文且数据集一致 ✓。
- 4 装备（SNIPER OVERWATCH、TVID-FEED TRIANGULATION、STARSHELL FLARE、ADVANCED CAMOUFLAGE）名单双向一致。

### 措辞差异（不覆盖）
- STARSHELL FLARE：数据集缺“(see universal equipment)”括注（官方 RAW 485-486）——跨引用括注。
- Elite Fieldcraft（card 2）：数据集缺“(see Kill Team Core Book)”括注（官方 RAW 348）。
- 令牌 tok[2] 名称“Coolheaded token”缺连字符（官方“Cool-headed token”，RAW 318-320）；覆盖层不支持令牌名替换，记于此。
- Vox-Relay Beacon Expendable：“kill / elimination op”斜杠两侧空格（官方“kill/elimination op”，RAW 204）；归一后同。

### 问答（已覆盖 1 条）
- RULES COMMENTARY AUGUST '26 1 条（GUIDE 阵亡后已侦察地形仍有效）→ 覆盖层新增 1 条 append 至 faq。

### 令牌
- 10 令牌（Advanced Camouflage、Medic、Cool-headed、Issue Mission、Melta Mine marker、Fieldcraft Points、Patience、Starshell Flare、Tvid-feed Triangulation、Sniper Overwatch）与官方 MARKER/TOKEN GUIDE（RAW 312-336）双向一致（除 tok[2] 连字符）。

### ERRATA
- 本 PDF 无现行 ERRATA 节（仅 PREVIOUS ERRATAS 两条，均已并入正文）✓。
