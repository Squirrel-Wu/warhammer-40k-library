# 官方比对：wolf-scouts（Wolf Scouts 狼斥候）

官方档：`kt_data/official/wolf-scouts.txt`（eng_02-12_kill_team_team_rules_wolf_scouts…，pdf 15 页，last-modified 2026-11-27，含 ERRATA AUGUST '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES）
数据集：`kt_data/teams/wolf-scouts.json`（source=merged，8 特工）

## 一行结论
比对条目数：约 62（8 特工全量＋2 阵营规则＋8 计谋＋4 装备＋10 令牌＋3 问答）｜数值不一致：0｜名单缺失：0｜文本滞后：1（已覆盖）｜措辞差异：2

## 武器面板小计：一致（8/8 特工；多档位：Plasma pistol/gun standard/supercharge、Long-las 无此队——注意 Frosteye 仅单档 Instigator bolt carbine）

## 明细

### 特工属性（8/8 一致）
Pack Leader/Fangbearer/Frosteye/Gunner/Hunter/Trapmaster/Rune Priest Skjald 3/7"/3+/13/⌀32mm；Fenrisian Wolf 2/8"/5+/9/⌀60x35mm。

### 武器面板逐件核对
- 全一致（含 AUG '26 勘误已并入：Absolvor bolt pistol 4 3+ 4/5 R8 Piercing Crits 1；Fangs Atk 4；Jaws of the World Wolf Atk 4；Frosteye 的 (heavy) 档已删、(mobile) 改名 Instigator bolt carbine 4 3+ 3/4 Piercing Crits 1, Silent——数据集均为现行）；Thunderclap 5 2+ 2/2 PSYCHIC, Range 6", Saturate, Seek Light, Stun, Torrent 2"；Runic stave 5 3+ 4/6 PSYCHIC, Shock；Combat blade 各特工 Atk 5/4 混合均与数据集一一对应。

### 能力/动作（双向一致）
Lupine Guile、Grizzled Veteran（含勘误附加句）、Spiritual Chirurgy（正文版）、HEALING BALMS（含勘误条件）、Storm-veiled Execution、HUNTER'S SENSES、Tempest's Fury、Fierce Temperament、Cast the Runes（官方 RAW 133 印刷作“OCP”为 PDF 抽取字形痕迹，LAYOUT 同位为 0CP，数据集 0CP 正确）、CALL THE STORM、Haywire Mine、Proximity Mine、Instinctive Predator、Pounce 文本逐字一致（含全局 “wholly within your STORM” 修订，除滞后条外均已是现行）。

### 文本滞后（已覆盖）：STORM'S BITE 缺“wholly”
- 数据集：“…fighting against an enemy operative that's **within** your STORM…”；现行正文（RAW 288-292）为“that's **wholly** within your STORM”（ERRATA AUGUST '26 全局改文，RAW 433-435）→ 覆盖修正 ploys.strategy[1].text.en。

### 历史勘误差异（判定已废止，不覆盖，不记滞后）
- Spiritual Chirurgy：PREVIOUS ERRATAS（RAW 520-525）改作“…are not affected by enemy operatives' Shock and Stun weapon rules and you can ignore any changes to their APL stat.”；现行正文（RAW 10-14）与数据集、Wahapedia 现行转录均为“You can ignore any changes to the stats…from being injured…”版 → 判定废止。
- FROST WEAPONS：PREVIOUS ERRATAS（RAW 552-557）含“…and one friendly WOLF SCOUT PACK LEADER operative's power weapon has the Lethal 4+ weapon rule (if any).”；现行正文（RAW 407-409）、数据集、Wahapedia 均无 → 判定废止。

### 待定（不覆盖）：TALISMANIC TROPHIES 时点短语
- 现行正文（RAW 394-399）：“…is fighting or retaliating, **in the Resolve Attack Dice step,** you can subtract 1 from the damage inflicted on it from one normal success.”（数据集同）。
- PREVIOUS ERRATAS（RAW 594-598）改文无该时点短语；Wahapedia 现行转录亦无（取勘误版）。官方文档内部矛盾且两转录源各取一边 → 标待定。数据集位置：equipment.faction[3].text.en。

### 计谋/装备
- 4 战略（CLOAKED BY THE STORM、STORM'S BITE、TEMPESTUOUS WRATH、SAVAGE FIGHTERS）＋4 交火（ACUTE SENSES、TOUCHED BY LOKYAR、COUNTERATTACK、TRANSHUMAN PHYSIOLOGY）＋4 装备（FROST WEAPONS、WOLFTEETH NECKLACES、RUNIC CHARMS、TALISMANIC TROPHIES）名单双向一致；SAVAGE FIGHTERS/ELEMENTAL STORM/HEALING BALMS 等勘误改文均已并入正文 ✓。
- 2 阵营规则（ELEMENTAL STORM、HUNTING ASTARTES）逐字一致 ✓。

### 措辞差异（不覆盖）
- TRANSHUMAN PHYSIOLOGY fluff：数据集“would kill alesser being”缺空格（官方 RAW 340 “kill a lesser being”）；fluff 字段不在覆盖层支持范围内，记于此。
- Cast the Runes：官方 RAW 133 “OCP” 字形痕迹（数据集 0CP 正确，不作差异）。

### 问答（已覆盖 3 条）
- PREVIOUS RULES COMMENTARIES 3 条（60x35mm 底座旋转移动量法；STORM 不可透过 Wall 地形测量；Counterattack 免费 Fight 引发 Frenzy 的时机）→ 覆盖层新增 3 条 append 至 faq。

### 令牌
- 10 令牌（Runic Charms、Wolfteeth Necklaces、Storm marker、Cast the Runes、Haywire Mine marker、Call the Storm、Hunter's Senses、Pounce、Lupine Guile、Guard）与官方 MARKER/TOKEN GUIDE（RAW 220-242）双向一致。
