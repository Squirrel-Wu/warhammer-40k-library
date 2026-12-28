# 官方比对：wrecka-krew（Wrecka Krew 破坏小子）

官方档：`kt_data/official/wrecka-krew.txt`（eng_17-06_kill_team_team_rules_wrecka_krew…，pdf 13 页，last-modified 2026-06-09，含 RULES COMMENTARY JUNE '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES）
数据集：`kt_data/teams/wrecka-krew.json`（source=merged，7 特工）

## 一行结论
比对条目数：约 58（7 特工全量＋2 阵营规则＋8 计谋＋4 装备＋11 令牌＋3 问答）｜数值不一致：0（Tankhammer (detonate)＝`*`、Pulsa rokkit＝`-` 官方即非数值，数据集一致）｜名单缺失：0｜文本滞后：0｜措辞差异：4（3 处实质文字损伤已覆盖＋2 问答节缺失已覆盖）

## 武器面板小计：一致（7/7 特工；多档位：Two rokkit pistols focused/salvo、Tankhammer bash/detonate）

## 已知点核实：Tankhammer (detonate) 与 Pulsa rokkit 伤害
- 官方 Tankhammer (detonate)（RAW 78）DMG 列＝`*`（伤害由 *Detonate 规则 D6+6 / 2D6+6 决定）；数据集 damage_raw="*"、dmg_normal/dmg_crit=null ✓ 一致。
- 官方 Pulsa rokkit（RAW 141）DMG 列＝`-`（伤害由 *Pulsa 规则 D3 决定）；数据集 damage_raw="-"、双 null ✓ 一致。均无需覆盖。

## 明细

### 特工属性（7/7 一致）
Boss Nob 2/6"/4+/14/⌀40mm；Bomb Squig 2/6"/5+/5/⌀25mm；Breaka Boy Demolisha/Fighter/Krusha、Tankbusta Gunner/Rokkiteer 2/6"/4+/12/⌀32mm。

### 武器面板逐件核对
- 全一致：Rokkit pistol 6 5+ 4/5 R8 Blast 1"；Two rokkit pistols (focused) 6 4+ …Blast 1", Ceaseless；(salvo) 6 5+ …Blast 1", Salvo*；Choppa 4 3+ 4/5；Smash hammer 4 3+ 5/6 Brutal；Explosives 6 4+ 4/5 Blast 1", Limited 1, Explosive*；Bite 3 4+ 4/5；Tankhammer (bash) 4 3+ 4/5；(detonate) 4 3+ * Lethal 5+, Limited 1, Detonate*；Knucklebustas 4 3+ 5/6 Brutal, Shock, Smash*；'Eavy rokkit launcha 6 4+ 4/5 Blast 1", Heavy (Dash only)；Rokkit launcha 6 5+ 4/5 Blast 1"；Rokkit rack 6 5+ 4/5 Blast 2", Heavy (Reposition only), Limited 1, Relentless；Pulsa rokkit 6 5+ - Heavy (Reposition only), Limited 1, Pulsa*；Fists 3 3+ 3/4（两处，数据集 H3+ 正确）。

### 能力/动作（双向一致）
Wrecka Boss、*Salvo、*Explosive、Stoopid、Boom!、Expendable、Reckless Temperament、*Detonate、BREAK STUFF（1AP）、*Smash、Armoured Up、Kompetitive Streak、*Pulsa、Shokkwave 文本逐字一致。

### 实质文字损伤（已覆盖 3 条）
1. JUST A SCRATCH：数据集“Use this fire fight ploy”→ 官方“firefight”（RAW 311-312）→ 覆盖修正。
2. PROPPA SCRAP：数据集缺两处“WRECKA KREW”限定词且“two Fight actions”误作“two FIGHT actions”（官方 RAW 287-290）→ 覆盖修正。
3. GLYPHS：数据集“any Wrecka point s.”词中空格（官方 RAW 357）→ 覆盖修正。

### 计谋/装备
- 4 战略（WAAAGH!、DESTRUCTION、TUFF GITZ、AMPED UP）＋4 交火（JUST A SCRATCH、PROPPA SCRAP、DEMOLITION JOB、KABOOM!）＋4 装备（ENGINE OIL、GLYPHS、DRILL ROKKITS、EXTRA ARMOUR）名单双向一致；PREVIOUS ERRATAS（TANKED UP、WRECKA RAMPAGE、SALVO、DETONATE、EXPENDABLE、EXTRA ARMOUR）均已并入正文且数据集一致 ✓。

### 措辞差异（不覆盖）
- TANKED UP：数据集“activations / counteractions”（斜杠两侧空格）vs 官方“activations/counteractions”（RAW 177）；空白归一后同。
- KABOOM!：数据集缺括注“(see faction equipment)”（官方 RAW 302-303）——跨引用括注，无含义差异。
- 令牌 tok[7] 名称“Engine oil”缺“token”后缀（官方“Engine Oil token”，RAW 198-199）；覆盖层不支持令牌名替换，记于此。
- 令牌总数 11 与官方 MARKER/TOKEN GUIDE（RAW 179-199）双向一致（其余名称一致）。

### 问答（已覆盖 3 条）
- RULES COMMENTARY JUNE '26 1 条（Boom! 在 Door/Hatchway Fight 的副目标）＋PREVIOUS RULES COMMENTARIES 2 条（Smash 移动中触发“结束动作”标记不结束 Fight；Tanked Up 冲锋 APL 加值时点）→ 覆盖层新增 3 条 append 至 faq。
