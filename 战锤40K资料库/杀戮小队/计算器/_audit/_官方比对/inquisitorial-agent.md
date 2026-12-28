# 官方比对：inquisitorial-agent（Inquisitorial Agents 审判庭特工）

官方档：`kt_data/official/inquisitorial-agent.txt`（eng_02-12_kt_team_rules_inquisitorial_agents…，pdf 20 页，last-modified 2026-11-27，含 ERRATA NOVEMBER '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES）
数据集：`kt_data/teams/inquisitorial-agent.json`（source=merged，18 特工条目）

## 一行结论
比对条目数：约 132（18 特工全部武器 47 行/属性/能力 40 条＋1 阵营规则（含六组征召卡）＋8 计谋＋4 装备＋12 令牌＋4 问答＋17 条勘误核验）｜数值不一致：0｜名单缺失：0（双向；Vox-Operator 卡吸附的 Combat dagger 行系 COMBAT DAGGERS 装备表，非卡面武器）｜文本滞后：0（1 处官方勘误新增句数据集为同义改写，已覆盖）｜措辞差异：8

## 武器面板小计：一致（18/18 特工、47/47 行；多档位：Scoped plasma pistol、Plasma cannon、Plasma gun、Grenade launcher、Hot-shot volley gun、Heavy bolter standard/supercharge、focused/sweeping 等；Plasma cannon (supercharge) 官方 WR 跨行折行含 Piercing 1（RAW 293-294），数据集一致）

## 明细

### 特工属性（18/18 一致）
Interrogator/Tome-Skull/Autosavant 等 2/6"/5+ 或 4+/5-8/⌀25mm；Gun Servitor 1/5"/4+/11/⌀32mm；三名 Sister of Silence 2/6"/3+/8/⌀32mm；Tempestus Scion 系 2/6"/4+/8/⌀25mm（官方 RAW 21-28、41-48、76-83、97-102、115-122、132-138、150-156、173-179、191-197、208-215、246-253、263-270、281-287、314-321、332-339、352-358、369-376、402-409）。

### 武器面板逐件核对（47 行全一致）
Extended stock relic autopistol 4 3+ 2/4 R12, Lethal 5+；Fists 3 4+ 2/3；Mechanical appendages 3 5+ 1/2；Autopistol 4 4+ 2/3 R8（×5）；Knife 1 2+ 5/7 Lethal 5+；Polearm 4 3+ 4/5；Paired blades 4 3+ 3/5 Balanced, Rending；Shotgun 4 3+ 3/3 R6；Hand flamer 4 2+ 3/3 R6, Saturate, Torrent 1"；Chainsword 4 4+ 4/5；Eviscerator 4 4+ 5/6 Brutal（勘误 Hit 4+ ✓）；Scoped plasma pistol (standard) 4 3+ 3/5 R12, Piercing 1；(supercharge) 4 3+ 4/5 R12, Hot, Lethal 5+, Piercing 1；Suppressed autopistol 4 3+ 2/3 R8, Silent；Boltgun 4 3+ 3/4；Gun butt（4 4+ 2/3 与 3 4+ 2/3 两款）；Flamer 4 2+ 3/3 R8, Saturate, Torrent 2"（×2）；Heavy bolter (focused) 5 4+ 4/5；(sweeping) 4 4+ 4/5 Heavy (Dash only), Piercing Crits 1, Torrent 1"；Multi-melta 4 4+ 6/3 Devastating 4, Heavy (Dash only), Piercing 2；Plasma cannon (standard) 4 4+ 4/6 Blast 2", Heavy (Dash only), Piercing 1；(supercharge) 4 4+ 5/6 …Hot, Lethal 5+, Piercing 1；Executioner greatblade 4 3+ 4/6 Lethal 5+；Hot-shot lasgun 4 3+ 3/4；Grenade launcher (frag) 4 3+ 2/4 Blast 2"；(krak) 4 3+ 4/5 Piercing 1；Hot-shot volley gun (focused) 5 3+ 3/4 Piercing Crits 1；(sweeping) 4 3+ 3/4 Piercing Crits 1, Torrent 1"；Meltagun 4 3+ 6/3 R6, Devastating 4, Piercing 2；Plasma gun (standard)/(supercharge)；Combat dagger 3 4+ 3/4（装备面板）。官方有而数据集无：无；反向：无。

### 已覆盖（2 条替换＋4 条问答补录）
1. **ABSOLUTE AUTHORITY（ploys.firefight[0]）**：官方末句 “This ploy costs 1 additional CP to use if the opponent's ploy is a strategy ploy.”（RAW 703-704；ERRATA NOVEMBER '26 RAW 828-831 新增句）；数据集为同义改写 “If the opponent uses a strategy ploy, this firefight ploy costs 1 additional CP.” → 按官方逐字替换整段。
2. **COMBAT DAGGERS（equipment.faction[1]）**：数据集表头前冗余武器名 “Combat dagger” → 按官方逐字替换（RAW 765-770，面板 Combat dagger 3 4+ 3/4 两边一致）。
3-6. PREVIOUS RULES COMMENTARIES 4 条问答（Quarry 连杀选新猎物时点、征召 EXACTION SQUAD 的 Ruthless Efficiency 仅限被征召者、Absolute Authority 须在计谋宣言时使用、Intense Scrutiny 使 2" 例外扩为 4"）→ append 至 faq（数据集原为空）。

### 正文 vs 勘误史矛盾（以现行正文为准，数据集一致，无覆盖，记录备查）
- **INQUISITORIAL TOMES（审判之书）触发时点**：PREVIOUS ERRATAS（RAW 850-857）首段改文含 “STRATEGIC GAMBIT if this operative is in the killzone **and/or when this operative is activated**.”；现行正文（RAW 52-53）与数据集均无 “and/or when this operative is activated”（仅限位于 killzone 时）。按红线以正文为准，数据集无滞后。
- **MEDIC!**：勘误版含 “can **then** immediately perform”（RAW 888）；正文（RAW 328）与数据集为 “can immediately perform”。
- 其余 15 条 PREVIOUS ERRATAS（TEAM SELECTION Piercing 限制、SCRIVENER、CHASTEN、Denunciation/Sanctification 改文、SCRY 删句、PISTOL BARRAGE、EVISCERATOR Hit 4+、MACHINE 末 bullet、EXPENDABLE 改文、CONSECRATED TOME 删第二段、DENOUNCE、INTIMIDATING PRESENCE、ARMOURED BODYSUITS、SERVO-SKULL、INQUISITORIAL TOMES 的 Sanctification “(to a minimum of 2)”）均已并入正文且数据集一致 ✓。

### 计谋/装备/令牌
- 4 战略（DENOUNCE、INTENSE SCRUTINY、QUARRY、IRREFUTABLE JURISDICTION）文本与 fluff 一致（DENOUNCE 的 fluff “None escape…” 为官方原文，全库扫描误报已判）＋4 交火（ABSOLUTE AUTHORITY 已覆盖、RELENTLESS IN PURSUIT、THE EMPEROR'S WILL、INTIMIDATING PRESENCE）一致；交火计谋数据集 cp=1（核心默认）与官方无标注一致。
- FR[0] Inquisitorial Requisition：官方为总则卡＋续卡＋VOX-OPERATOR 示例（RAW 413-452）；数据集合并逐字一致（bullet 写作 “-”、官方文本流 “INQUISITORIAL AGENT .” 句号前多一空格为抽取伪迹，数据集已洁净，记录）；六张征召选军卡（EXACTION SQUAD／DEATH KORPS／KASRKIN／SISTERS OF SILENCE／IMPERIAL NAVY BREACHERS／TEMPESTUS SCIONS）属选军信息，数据集无此节，非比对范围。
- 4 装备（INQUISITORIAL ROSETTE、COMBAT DAGGERS 已覆盖、ARMOURED BODYSUITS、SERVO-SKULL）一致。
- 12 令牌（Denounce token、Medic token、Chasten token、Servo-skull token、Denunciation token、Protection token、Quarry token、Tome-skull marker、Sanctification token、Guidance token、Weathered token、Inquisitorial Rosette token）与 MARKER/TOKEN GUIDE（RAW 671-689）双向一致。

### 措辞差异（不覆盖，记录）
1. Expendable：数据集 “kill / elimination op”（斜杠两侧空格），官方 “kill/elimination op”（RAW 84）。
2. No Escape：数据集 “activation / counteraction”，官方 “activation/counteraction”（RAW 111-112）。
3. Inquisitorial Tomes、Machine、SCRY、Psychic Null、Adaptive Equipment 的 bullet 点在数据集展平丢失（官方 RAW 61-75、12-20、220-224、260-262、345-348）。

### 其他
- 选军构成（1 INTERROGATOR＋1 TOME-SKULL＋5 选＋征召规则、Piercing 2/X 限制）为选军信息，非比对范围（Piercing 限制句属 TEAM SELECTION 勘误，已并入官方选军节，数据集无此节）。
