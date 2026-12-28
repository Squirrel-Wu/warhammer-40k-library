# 官方比对：hunter-clade（Hunter Clade 猎手修会）

官方档：`kt_data/official/hunter-clade.txt`（eng_28-10_kill_team_team_rules_hunter_clade…，pdf 17 页，last-modified 2026-10-26，含 ERRATA OCTOBER '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES；无 MARKER/TOKEN GUIDE 节）
数据集：`kt_data/teams/hunter-clade.json`（source=merged，14 特工）

## 一行结论
比对条目数：约 108（14 特工全部武器 43 行/属性/能力 31 条＋1 阵营规则（含五条教义令）＋8 计谋＋4 装备＋0 令牌＋1 问答＋9 条勘误核验）｜数值不一致：2（两名 Gunner 底座，已覆盖）｜名单缺失：0（双向）｜文本滞后：0｜措辞差异：7（其中 3 处文本错误/损坏已覆盖，含 1 处占位符泄漏）

## 武器面板小计：一致（14/14 特工、43/43 行；多档位：Plasma caliver standard/supercharge、Transuranic arquebus mobile/stationary；官方脚注用上标数字 1/2（Arc rifle¹、Plasma caliver¹、Transuranic arquebus²，RAW 151-160、230-239），数据集 rules 不带脚注记号，脚本正文/面板内容一致）

## 明细

### 特工属性（12/14 一致，2 处底座已覆盖）
两名 Sicarian Princeps 2/6"/4+/11/⌀40mm；两名 Alpha 2/6"/4+/8/⌀25mm；两名 Sicarian Warrior 2/6"/4+/10/⌀40mm；其余 Skitarii 2/6"/4+/7/⌀25mm。**Skitarii Ranger Gunner 与 Skitarii Vanguard Gunner 官方卡面底座 60x35（RAW 171、250；RULES COMMENTARY RAW 690-691 亦明示 "60x35mm base"），数据集误作 ⌀25mm** → 覆盖层替换 operatives[7].base／operatives[11].base＝⌀60x35mm（按数据集底座字段惯例加 ⌀ 前缀与 mm 后缀，同 exodite ⌀75x42mm 款）。

### 武器面板逐件核对（43 行全一致）
Flechette blaster 5 3+ 2/2 R8, Saturate, Silent；Stubcarbine 4 3+ 3/4 Ceaseless；Power weapon 4 3+ 4/6（Princeps/Infiltrator）与 4 4+ 4/6（Alpha）Lethal 5+；Taser goad 4 3+ 3/4（Princeps）与 4 4+ 3/4（Alpha）Lethal 5+, Shock；Chordclaw & transonic blades 5 3+ 4/6 Balanced, Rending；Chordclaw & transonic razor 5 3+ 4/5 Balanced；Transonic blades 5 3+ 4/6 Rending；Arc pistol 4 3+ 4/5 R8, Piercing 1, Stun；Galvanic rifle 4 3+ 3/4 Heavy (Reposition only), Piercing Crits 1；Master-crafted radium pistol 4 3+ 2/4 R8, Balanced, Rending；Phosphor blast pistol 4 3+ 3/4 R8, Blast 1", Severe；Arc maul 4 4+ 4/5 Shock；Gun butt 3 4+ 2/3（其余）与 3 3+ 2/3（Infiltrator 卡面）；Radium carbine 4 3+ 2/4 Rending；Arc rifle 4 3+ 4/5 Piercing 1, Stun；Plasma caliver (standard) 4 3+ 4/6 Piercing 1；(supercharge) 4 3+ 5/6 Hot, Lethal 5+, Piercing 1；Transuranic arquebus (mobile) 4 3+ 4/3 Devastating 2, Heavy (Dash only), Piercing 1；(stationary) 4 2+ 4/3 Devastating 3, Heavy, Piercing 1, Severe。官方有而数据集无：无；反向：无（脚本告警源于 RAW 名称跨行折行，人工核读 RAW 150-161、229-240 后确认两档俱在且逐字一致）。

### 已覆盖（5 条替换＋1 条问答补录）
1. **ploys.firefight[3] OMNISSIAH'S IMPERATIVE：数据集 text.en＝"$19"（转录占位符泄漏）** → 按官方逐字整段替换（主卡 RAW 558-577＋续段 RAW 512-525；五条教义 bullet＋末段说明）。勘误史中"先加后删"的 D3+1 伤害句现行正文不存在 ✓。
2-3. 两名 Gunner 底座 ⌀60x35mm（见上）。
4-5. ACCELERANT AGENTS／COMMAND OVERRIDE 的 fluff 数据集丢连字符（"aggressioninducing"／"evershifting"）→ 按官方逐字替换（RAW 504-507、548-550）。
6. RULES COMMENTARY 1 条问答（60x35mm 底座转动计量）→ append 至 faq（数据集原为空）。

### 能力/动作（双向一致，除格式差）
Canticle of Shroudpsalm/Destruction/Elimination/the Glow、Control Protocol、Targeting Protocol、Rad-Saturation、Wasteland Stalker、SIGNAL、SPOT——名单双向一致。Canticle of the Glow 数据集 "Rad-Saturation" 连写 vs 官方文本流 "Rad- Saturation"（RAW 87-88 连字符跨行折行）——PDF 抽取伪迹，数据集即渲染正文，不覆盖。SPOT 的 bullet 展平（RAW 218-219、297-298），记录。

### 阵营规则/计谋/装备
- FR[0] Doctrina Imperatives：官方为总则卡（RAW 320-342）＋五条教义块（Protector/Conqueror/Bulwark/Aggressor/Neutral，RAW 418-445，印于计谋页）；数据集合并进一条、逐字一致（含勘误后的 Bulwark 改文 ✓ 与总则第一/二段改文 ✓）。扫描中该条命中"含None"为误报（"Neutral Imperative Optimisation: None. Deprecation: None." 为官方原文）。
- 4 战略＋4 交火文本一致（SCRAPCODE OVERLOAD 已含 ERRATA OCTOBER '26 的 "(excluding Breach and Operate Hatch)" ✓）；4 装备（RAD BOMBARDMENT、REDUNDANCY SYSTEMS、REFRACTOR FIELD、EXTREMIS MIND-LINK）逐字一致。
- 令牌：官方 PDF 无 MARKER/TOKEN GUIDE 节，数据集 tokens 为空 ✓ 一致。

### ERRATA/RULES COMMENTARY
- ERRATA OCTOBER '26：SCRAPCODE OVERLOAD ✓。
- PREVIOUS ERRATAS 9 条（选军星注改文、CANTICLE OF SHROUDPSALM 改文、Control Protocol 新增、IMPERIUM 关键字新增、OMNISSIAH'S IMPERATIVE 三则（加 D3+1→后删、Aggressor bullet 改文）、DOCTRINA 总则改文、Bulwark 改文）均已并入现行正文且数据集一致 ✓。
- PREVIOUS RULES COMMENTARIES 1 条问答 → 覆盖层 append 至 faq。

### 全库扫描关联
本队 ploys.firefight[3].text.en="$19" 为全库扫描（见 `_audit/_官方比对/_全库损坏文本扫描.md`）确认的两处真实损坏之一；另一处在 canoptek-circle（非本批范围，已列入扫描文件移交）。
