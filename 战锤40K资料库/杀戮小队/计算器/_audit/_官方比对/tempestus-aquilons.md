# 官方比对：tempestus-aquilons（Tempestus Aquilons 风暴强袭兵）

官方档：`kt_data/official/tempestus-aquilons.txt`（eng_tempestus_aquilons_online_rules…，pdf 15 页，last-modified 2026-08-19，含 ERRATA AUGUST '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES、DESIGNER'S COMMENTARY）
数据集：`kt_data/teams/tempestus-aquilons.json`（source=merged，8 特工）。重点核查伴随单位 Servo-Sentry：数据集为独立特工 op[6]（无并条残留），官方亦独立卡（RAW 104-123）。

## 一行结论
比对条目数：约 60（8 特工全量＋2 阵营规则＋8 计谋＋4 装备＋4 令牌＋1 问答）｜数值不一致：0｜名单缺失：0｜文本滞后：0（1 条待定）｜措辞差异：6（4 处实质文字损伤已覆盖＋1 非官方导语已覆盖＋2 处纯标点记录）

## 武器面板小计：一致（8/8 特工；多档位：Hot-shot laspistols focused/salvo/point-blank、Hot-shot long-las concealed/mobile/stationary、Plasma carbine standard/supercharge、Hot-shot volley gun focused/sweeping、Grenade launcher frag/krak）

## 明细

### 特工属性（8/8 一致）
Tempestor 3/6"/4+/9/⌀28mm；其余 2/6"/4+/8/⌀28mm；Servo-Sentry 2/4"/3+/10/⌀40mm。Tempestor 的 Fists 为 3 3+ 2/3（区别于其余特工 Fists 3 4+），数据集正确（RAW 55）。

### 武器面板逐件核对
- 全一致（含 Melta bomb 4 3+ 5/3 R3 Devastating 3, Heavy (Reposition only), Limited 1, Piercing 2——普伤 5/暴伤 3 倒挂正确；laspistols (salvo) 4 4+ 3/4 R8 Salvo*；point-blank 档数据集 kind=melee 为转录站推断，官方无近战/射击标注列）。官方连字符多为 U+2011（Hot‑shot、SERVO‑SENTRY、Command Re‑roll），按连字符归一后与数据集一致。

### 能力/动作（双向一致）
Tempestus Veteran、COMMAND、Grenadier、*Salvo、Gunfight、Sniper's Vantage、*Concealed Position、Machine、Turret、Vicious Knife Fighter、Dynamic、Rapid Insertion、Swift Landing。ERRATA AUGUST '26（Dynamic 删除“but can only use any remaining move distance…”）已并入正文且数据集一致 ✓。

### 实质文字损伤（已覆盖 4 条）
1. HOT DROP：数据集“landed or drop ped”（词中空格拆词）→ 覆盖修正（RAW 294-300）。
2. Gunfight：数据集“hot -shot laspistols (focused)”词中空格 → 覆盖修正（RAW 35-41）。
3. TEMPESTUS DAGGERS：数据集“…melee weapon: Tempestus dagger NAME ATK HIT DMG Tempestus dagger 3 4+ 3/4”重复行名 → 覆盖修正（RAW 348-358；官方表行 Tempestus dagger 3 4+ 3/4）。
4. DROP INSERTION：数据集 text.en 首段“Whether descending on thrumming grav-chutes…”为 Wahapedia 页面导语，官方 PDF 无此段（RAW 177-226 卡片直接以“When setting up…”开头）→ 覆盖替换为官方逐字全文；zh 未动，双语暂不对齐已记录。

### 计谋/装备
- 4 战略＋4 交火＋4 装备名单双向一致；SUDDEN OFFENSIVE、MAINTAIN MOMENTUM（含勘误改文）、EYE ABOVE、ADJUST COORDINATES、PROGENA、COMBAT STIMMS、DROP AUGURY、REMOTE OVERSEER 逐字一致。

### 待定 R1（不覆盖）：DROP AND SECURE 首条首句
- 正文（RAW 336-337）：“Until the Ready step of the next **Strategy phase**…”；数据集同。
- PREVIOUS ERRATAS（RAW 440-444）：改为“Until the Ready step of the next **turning point**…”；Wahapedia 现行转录取“turning point”（kt_data/wahapedia/teams/tempestus-aquilons.json），killteam.cn 取正文。
- 两种措辞时点等价（Ready step 属 Strategy phase，均在下一转折点开始），无实质含义差；官方文档内部矛盾且两转录源各取一边 → 标待定，不覆盖。数据集位置：ploys.strategy[3].text.en。

### 措辞差异（不覆盖）
- TEMPESTUS EXEMPLARS：数据集正文末“…for 1 less AP”与 fluff 末“…firefights”缺句号（官方 RAW 381、373-374）。
- DROP AND SECURE：见待定 R1（按归一比对两措辞不一致记于此）。

### 问答（已覆盖）
- PREVIOUS RULES COMMENTARIES 1 条（Gunfight 无弃骰仍可还击 1 骰）→ 覆盖层新增 append 至 faq。DESIGNER'S COMMENTARY（RAW 619 起）为评述散文，不入 faq。

### 令牌
- 4 令牌（Detected token、Drop marker、Drop and Secure token、Melta Bomb token）与官方 MARKER/TOKEN GUIDE（RAW 286-288）双向一致。
