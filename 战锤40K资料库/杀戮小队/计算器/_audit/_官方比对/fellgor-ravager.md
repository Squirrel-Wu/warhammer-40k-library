# 官方比对：fellgor-ravager（Fellgor Ravagers 堕角兽掠夺者）

官方档：`kt_data/official/fellgor-ravager.txt`（eng_28-10_kill_team_team_rules_fellgor_ravagers…，pdf 13 页，last-modified 2026-10-26，含 ERRATA OCTOBER '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES）
数据集：`kt_data/teams/fellgor-ravager.json`（source=merged，11 特工）

## 一行结论
比对条目数：约 55（11 特工全部武器/属性/能力＋1 阵营规则＋8 计谋＋4 装备＋7 令牌＋2 问答）｜数值不一致：0｜名单缺失：0｜文本滞后：0（2 条待定）｜措辞差异：3

## 武器面板小计：一致（11/11 特工；多档位：Plasma pistol standard/supercharge、Crackthorn whip ranged/melee；星号脚注 Headtaker*、Tactual Hunter*、Vicious Blows* 均以独立能力呈现且一致；Vicious claws 命中 4+ 已含勘误修订）

## 明细

### 特工属性（11/11 一致）
Deathknell 2/6"/**4+**/10/⌀32mm；其余 10 人 2/6"/5+/10/⌀32mm，唯 Ironhorn wounds 11（官方 RAW 24-31、44-51、62-68、85-91、111-117、128-134、148-154、175-181、198-204、247-253、213-219；Gnarlscar/Mangler 伤 10 已含勘误修订）。

### 武器面板逐件核对
- Deathknell：Autopistol 4 4+ 2/3 R8；Bludgeon 4 3+ 4/4 Brutal ✓（RAW 8-9）。
- Gnarlscar：Autopistol；Bionic fist 4 3+ 4/5 Brutal ✓（RAW 33-34）。
- Ironhorn：Corrupted pistol 4 4+ 3/5 R8 Rending；Plasma pistol (standard) 4 4+ 3/5 R8 Piercing 1；(supercharge) 4 4+ 4/5 R8 Hot, Lethal 5+, Piercing 1；Bludgeon 4 3+ 4/4 Brutal；Corrupted chainsword 4 3+ 4/5 Rending ✓（RAW 53-57）。
- Fluxbray：Triple cleavers 4 3+ 4/5 Ceaseless ✓（RAW 70）。
- Herd-Goad：Autopistol；Crackthorn whip (ranged) 4 2+ 2/3 R3" Lethal 4+, Stun；(melee) 4 3+ 2/3 Lethal 4+, Shock ✓（RAW 93-95）。
- Shaman：Autopistol；Tech-curse 4 3+ 1/3 PSYCHIC, Rending, Saturate, Seek Light；Braystave 4 3+ 3/5 Shock ✓（RAW 119-121；Seek Light 已含勘误修订）。
- Gorehorn：Autopistol；Skullcleaver 4 3+ 4/5 Lethal 5+, Headtaker* ✓（RAW 137-138）。
- Mangler：Vicious claws 4 4+ 4/6 Ceaseless, Tactual Hunter* ✓（RAW 156；hit 4+ 已含勘误修订）。
- Toxhorn：Autopistol；Cleaver 4 3+ 4/5 ✓（RAW 183-184）。
- Vandal：Mancrusher 4 4+ 5/5 Brutal, Vicious Blows* ✓（RAW 237）。
- Warrior：Autopistol；Bludgeon 4 3+ 4/4 Brutal；Cleaver 4 3+ 4/5 ✓（RAW 206-208）。
- 官方无数据集缺的武器/档位，反向亦无。

### 能力/动作（双向一致）
Icon Bearer、War Gong、GONG KNELL 1AP（“and ignore the Piercing weapon rule”已按勘误删除，数据集一致）、Sagacious、UNCOMPROMISING ATTACK 1AP、Call the Attack、Blade Whirl、CLEAVER FLURRY 2AP、Whip Control（两子弹点展平）、INCITE FURY 1AP（SUPPORT. 已按勘误删除，数据集一致）、APOPLECTIC REJUVENATION 1AP、MANTLE OF DARKNESS 1AP、Champion、*Headtaker（两子弹点展平）、*Tactual Hunter、Berserker（末句已含 OCT '26 勘误）、Savage、Toxic Blessings、Pox Bomb、*Vicious Blows、SWEEPING BLOW 1AP、Warrior Frenzy 文本均与官方逐字一致。

### 阵营规则/计谋/装备
- FRENZY 阵营规则：两段子弹点＋失能判定六条＋对手计分段全部在数据集，与官方正文一致（RAW 324-344、254-280；第 4 子弹点已含 OCT '26 勘误“(excluding Breach and Operate Hatch)”）✓。
- 4 战略（VIOLENT TEMPERAMENT、AMBUSH、PELTING FIREPOWER、RECKLESS DETERMINATION）＋4 交火（ANIMALISTIC FURY、BLOODSENSE、RUTHLESS RAMPAGE、WILD RAGE）＋4 装备（CHAOS SIGIL、WAR PAINT、BRASS ADORNMENTS、GORE MARKS）名单双向一致；除 R2 两条待定外正文与 fluff 一致。

### R2 待定（不覆盖）：官方 PDF 正文与自身 PREVIOUS ERRATAS 矛盾
1. **AMBUSH 第二句**：现行正文“…that’s ambushing is fighting, you can retain one of your normal successes as a critical success instead.”（RAW 393-395）；PREVIOUS ERRATAS（RAW 549-554）称第二句改为“…you can retain one of your fails as a normal success instead of discarding it, **or you can retain one of your normal successes as a critical success instead.**”——正文缺“失败骰保留为普通成功”选项，矛盾，标待定。**含义差异（多一个选项）**，如裁定按勘误，需替换 strategy[1].text.en 第二句。
2. **RECKLESS DETERMINATION**：现行正文“…you can retain one of your defence dice as a normal success without rolling it.”（RAW 369-373）；PREVIOUS ERRATAS（RAW 555-561）版本末尾多“(in addition to a cover save, if any)”——正文缺该括注，矛盾，标待定。**含义差异（能否与掩护存档叠加）**，如裁定按勘误，需在 strategy[3].text.en 末尾补括注。

### ERRATA 核对
- ERRATA OCTOBER '26 两条均已并入正文与数据集 ✓（FRENZY 第 4 子弹点、BERSERKER 末句）。
- PREVIOUS ERRATAS 其余各条（GONG KNELL 删 Piercing 忽略、Gnarlscar/Mangler 伤 10、INCITE FURY 删 SUPPORT.、CALL THE ATTACK、VICIOUS CLAWS hit 4+、MANTLE OF DARKNESS、TECH-CURSE Seek→Seek Light、FRENZY 子弹点、失能判定新子弹点）均已并入 ✓（AMBUSH/RECKLESS DETERMINATION 见 R2 待定）。

### 措辞差异（不覆盖，记录）
1. WILD RAGE fluff：数据集“terrif ying”词中空格（官方“terrifying”，RAW 441）。
2. FRENZY 第 4 子弹点数据集末尾缺句号（官方 RAW 341 有句号）。
3. 令牌名大小写（官方 guide RAW 282-296；7 令牌集合双向一致：Frenzy、Gong Knell、Mantle of Darkness、Chaos Sigil、Brass Adornments、Gore Marks、Pelting Firepower）。

### 问答（已覆盖 2 条）
- PREVIOUS RULES COMMENTARIES 2 条：①暴击成功但暴伤 0 不能给 Frenzy 特工记失能；②被对手规则重掷/替换的骰不能再受 Violent Temperament 重掷（只可重掷未被动过的骰）→ 覆盖层 append ×2。

### 其他
- archetypes: Seek & Destroy/Recon ✓（RAW 299）；选军表（RAW 301-320、668-699）、特工简介与引语（RAW 576-658）非比对范围。
