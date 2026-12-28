# 官方比对：hierotek-circle（Hierotek Circle 圣刻环阵）

官方档：`kt_data/official/hierotek-circle.txt`（eng_02-12_kill_team_team_rules_hierotek_circle…，pdf 17 页，last-modified 2026-11-27，含 ERRATA NOVEMBER '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES）
数据集：`kt_data/teams/hierotek-circle.json`（source=merged，9 特工）

## 一行结论
比对条目数：约 60（9 特工全部武器/属性/能力＋3 阵营规则＋8 计谋＋4 装备＋13 令牌＋4 问答）｜数值不一致：0｜名单缺失：0｜文本滞后：0（3 条待定）｜措辞差异：5

## 武器面板小计：一致（9/9 特工；多档位：Aeonstave/Entropic lance/Abyssal lance/Staff of light/Arcane conduit 各 ranged+melee；星号脚注 Magnify*（9 处）与阵营规则 MAGNIFY 一致；罕见规则“2\" Devastating 1”（Tesla carbine、Abyssal lance）两边一致）

## 明细

### 特工属性（9/9 一致）
Chronomancer/Psychomancer 3/6"/3+/14/⌀40mm；Technomancer 3/6"/3+/14/⌀50mm；Plasmacyte Accelerator/Reanimator 2/7"/5+/5/⌀25mm；Apprentek 3/6"/3+/11/⌀32mm；Deathmark 2/5"/3+/10/⌀32mm；Immortal Despotek 2/5"/3+/11/⌀32mm；Immortal Guardian 2/5"/3+/10/⌀32mm（官方 RAW 36-42、50-56、162-168、187-193、245-251、270-276、302-308、318-325、337-343）。

### 武器面板逐件核对
- Chronomancer：Aeonstave (ranged) 5 3+ 3/3 Blast 2", Lethal 5+, Stun, Magnify*；Entropic lance (ranged) 4 3+ 5/3 Devastating 3, Piercing 1, Magnify*；Aeonstave (melee) 4 4+ 3/4 Lethal 5+, Shock；Entropic lance (melee) 4 4+ 3/6 ✓（RAW 45-48）。
- Psychomancer：Abyssal lance (ranged) 5 3+ 2/2 Blast 2", 2" Devastating 1, Piercing 2, Magnify*；(melee) 4 4+ 4/4 Devastating 1 ✓（RAW 33-34）。
- Technomancer：Staff of light (ranged) 6 3+ 3/4 Rending, Magnify*；(melee) 4 4+ 3/5 Rending ✓（RAW 159-160）。
- Plasmacyte Accelerator：Spark 4 4+ 2/3 R4" Piercing 1；Claws 3 5+ 1/2 ✓（RAW 171-172）。
- Plasmacyte Reanimator：Atomiser beam 4 4+ 3/4 R6" Lethal 5+；Claws ✓（RAW 235-236）。
- Deathmark：Synaptic disintegrator 4 2+ 4/3 Devastating 2, Heavy (Dash only), Piercing 1, Severe；Fists 3 3+ 3/4 ✓（RAW 254-256）。
- Apprentek：Arcane conduit (ranged) 4 3+ 4/5 Piercing 1, Magnify*；(melee) 3 4+ 3/5 ✓（RAW 295-296）。
- Immortal Despotek/Guardian：Gauss blaster 4 3+ 4/5 Piercing 1；Tesla carbine 5 3+ 3/3 2" Devastating 1；Bayonet 4 3+ 3/4 ✓（RAW 310-312、329-331）。
- 官方无数据集缺的武器/档位，反向亦无。

### 能力/动作（双向一致，除待定条）
INTERSTITIAL COMMAND ×3（CRYPTEK 版含 DESPOTEK 中转句；DESPOTEK 版含“(excluding Accelerate)”）、TIMESPLINTER 1AP、COUNTERTEMPORAL NANOMINE 1AP、CHRONOMETRON 1AP、HARBINGER OF DESPAIR 1AP、NIGHTMARE SHROUD 1AP、VISION OF MADNESS 1AP、CANOPTEK REPAIR 1AP（D3+3 已含 NOV '26 勘误）、AUGMENT WEAPON 1AP、REINFORCE METAL 1AP、Scuttler（两 Plasmacyte 各三子弹点，分别为 other than Accelerate/Reanimate）、ACCELERATE 1AP、REANIMATE 1/2AP、Apprentek Assistance、Deathmarked、MULTI-DIMENSIONAL VISION 1AP、Steadfast 文本均与官方逐字一致。

### R2 待定（不覆盖）：官方 PDF 正文与自身 PREVIOUS ERRATAS 矛盾（正文均为旧版，勘误未并入）
1. **TIMESPLINTER**：PREVIOUS ERRATAS（RAW 661-667）称效果改为“**SUPPORT.** Select one other expended…”，现行正文（RAW 21）与数据集均无“SUPPORT.”关键词——矛盾，标待定。**含义差异（是否 SUPPORT 动作，影响 CORTICAL CONTROL 等）**，如裁定按勘误，需在 operatives[0].abilities[1].text.en 首部加“SUPPORT. ”。
2. **CHRONOMETRON**：PREVIOUS ERRATAS（RAW 673-676）称末句改为“…whenever it’s shooting **against, fighting against or retaliating against** that selected operative.”，现行正文（RAW 76-77）与数据集均只有“whenever it’s shooting that selected operative.”——矛盾，标待定。**含义差异（近战是否也吃 Atk-1）**，如裁定按勘误，需替换 operatives[0].abilities[3].text.en 相应句。
3. **MAGNIFY（阵营规则）**：PREVIOUS ERRATAS（RAW 741-751）版为“…for the purposes of determining a valid target, **that Shoot action’s conditions,** cover and obscured.”，现行正文（RAW 473-475）与数据集均无“that Shoot action’s conditions”——矛盾，标待定。**含义差异（是否豁免射击动作条件）**，如裁定按勘误，需替换 faction_rules[1].text.en 相应句。

### ERRATA 核对
- ERRATA NOVEMBER '26（CANOPTEK REPAIR 2D3→D3+3）已并入正文与数据集 ✓（RAW 648-652 vs 正文 RAW 120-122）。
- PREVIOUS ERRATAS 其余各条（SCUTTLER、TIMESPLINTER 条件句、COUNTERTEMPORAL NANOMINE、NIGHTMARE SHROUD、AUGMENT WEAPON、INTERSTITIAL COMMAND 四特工、REANIMATED FUNCTION、LIVING METAL、REANIMATION PROTOCOLS、MAGNIFICATION CONDUITS、TESLA WEAVE）均已并入正文与数据集 ✓（TIMESPLINTER 的 SUPPORT.、CHRONOMETRON、MAGNIFY 见 R2 待定）。

### 计谋/装备（双向一致）
- 4 战略（RELENTLESS ONSLAUGHT、UNDYING ANDROIDS、METHODICAL ELIMINATION、COMMAND UNDERLINGS 两选项展平）＋4 交火（CORTICAL CONTROL、REANIMATED FUNCTION、LIVING LIGHTNING、DIMENSIONAL AMBUSH）＋4 装备（MAGNIFICATION CONDUITS、PHASE SHIFTER、TESSERACT CUBE、TESLA WEAVE）名单双向一致、正文与 fluff 一致。

### 措辞差异（不覆盖，记录）
1. Deathmarked：数据集“DEATHMARK ed tokens”断词（官方“Deathmarked tokens”，RAW 258）。
2. LIVING METAL：数据集与正文“(e.g. Reanimation Protocols)”缺“faction rule”二字（勘误版 RAW 729-730 有）。
3. DIMENSIONAL AMBUSH fluff：数据集末句缺句号（官方 RAW 545 有句号）。
4. 令牌名：数据集“Multidimensional Vision Token”vs 官方“Multi-dimensional Vision token”（RAW 419-421）；13 令牌集合双向一致（含 Despair/Reanimation/Countertemporal Nanomine marker）。

### 问答（已覆盖 4 条）
- PREVIOUS RULES COMMENTARIES 4 条全收：①Magnify 与被 Call the Storm 遮蔽的 WOLF SCOUT（不视为 obscured）；②Magnify 与烟雾（烟雾类规则无效果）；③Steadfast 与敌 APL-1 类规则并存时（先按 Steadfast 记 3 再总和减 1）；④Guard 反击不能对 Magnify 中转的敌特工打贴脸射击 → 覆盖层 append ×4。

### 其他
- archetypes: Security/Recon ✓（RAW 388）；选军表（RAW 390-413、872-905）、特工简介与引语（RAW 797-862）非比对范围。
