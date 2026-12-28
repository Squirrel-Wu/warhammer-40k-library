# 官方比对：legionary（Legionaries 军团战士）

官方档：`kt_data/official/legionary.txt`（eng_28-10_kill_team_team_rules_legionaries…，pdf 15 页，last-modified 2026-10-22，含 ERRATA OCTOBER '26 与 PREVIOUS ERRATAS）
数据集：`kt_data/teams/legionary.json`（source=merged，10 特工）

## 一行结论
比对条目数：约 52（10 特工全部武器/属性/能力＋2 阵营规则＋8 计谋＋4 装备＋9 令牌）｜数值不一致：0｜名单缺失：0｜文本滞后：0（4 条待定）｜措辞差异：4；无覆盖层（无数据集-正文实质不一致、无问答节）

## 武器面板小计：一致（10/10 特工；多档位：Plasma pistol/gun standard/supercharge、Heavy bolter/Reaper chaincannon focused/sweeping、Missile launcher frag/krak；星号脚注 Siphon Life*（两武器共用）以独立能力呈现且一致）

## 明细

### 特工属性（10/10 一致）
全部 3APL/6"移动/3+豁免/⌀32mm；Aspiring Champion/Chosen 伤 15，其余 8 人伤 14（官方 RAW 21-27、39-44、57-62、74-79、89-94、111-116、131-136、150-155、166-171、202-207）。

### 武器面板逐件核对
- Chosen：Plasma pistol (standard) 4 3+ 3/5 R8 Piercing 1；(supercharge) 4 3+ 4/5 R8 Hot, Lethal 5+, Piercing 1；Tainted bolt pistol 4 3+ 3/5 R8 Rending；Daemon blade 5 3+ 4/7 Lethal 5+ ✓（RAW 8-11）。
- Balefire Acolyte：Bolt pistol 4 3+ 3/4 R8；Fireblast 4 3+ 3/4 PSYCHIC, Blast 2", 1" Devastating 1, Saturate；Life siphon 5 3+ 3/3 PSYCHIC, Saturate, Siphon Life*；Fell dagger 5 3+ 3/4 PSYCHIC, Rending, Siphon Life* ✓（RAW 29-32）。
- Aspiring Champion：Plasma pistol ×2、Tainted bolt pistol、Power fist 5 4+ 5/7 Brutal、Power maul 5 3+ 4/6 Shock、Power weapon 5 3+ 4/6 Lethal 5+、Tainted chainsword 5 3+ 4/5 Rending ✓（RAW 46-52）。
- Anointed：Bolt pistol；Daemonic claw 5 3+ 4/5 Rending ✓（RAW 64-65）。
- Gunner：Bolt pistol；Flamer 4 2+ 3/3 R8" Saturate, Torrent 2"；Meltagun 4 3+ 6/3 R6" Devastating 4, Piercing 2；Plasma gun (standard) 4 3+ 4/6 Piercing 1；(supercharge) 4 3+ 5/6 Hot, Lethal 5+, Piercing 1；Fists 4 3+ 3/4 ✓（RAW 81-86）。
- Heavy Gunner：Bolt pistol；Heavy bolter (focused) 5 3+ 4/5 Heavy (Reposition only), Piercing Crits 1；(sweeping) 4 3+ …Torrent 1"；Missile launcher (frag) 4 3+ 3/5 Blast 2", Heavy (Reposition only)；(krak) 4 3+ 5/7 …Piercing 1；Reaper chaincannon (focused) 5 3+ 3/4 Ceaseless, Heavy (Reposition only), Punishing；(sweeping) 4 3+ …Torrent 2"；Fists ✓（RAW 138-147）。
- Icon Bearer/Warrior：Bolt pistol；Boltgun 4 3+ 3/4；Chainsword 5 3+ 4/5；Fists ✓（RAW 96-99、193-196）。
- Butcher：Bolt pistol；Double-handed chainaxe 5 4+ 5/7 Brutal ✓（RAW 138-139）。
- Shrivetalon：Bolt pistol；Flensing blades 5 3+ 3/5 Lethal 5+ ✓（RAW 173-174）。
- 官方无数据集缺的武器/档位，反向亦无。

### 能力/动作（双向一致）
Daemonic Aura、Soul Gorge（见 R2 待定 3）、In the Eyes of the Gods、Unleash Daemon（三子弹点展平，首句已含 OCT '26 勘误）、*Siphon Life（见 R2 待定 4）、Devastating Onslaught（两子弹点展平）、Icon Bearer、Favoured of the Dark Gods、Vicious Reflexes、Horrifying Dismemberment、GRISLY MARK 2AP（两子弹点＋限制句展平）、Infernal Pact 文本均与官方现行正文一致。

### 阵营规则/计谋/装备（双向一致）
- MARKS OF CHAOS：主规则＋5 张 MARK 卡（KHORNE/NURGLE/SLAANESH/TZEENTCH/UNDIVIDED）全部展平在 faction_rules[0]，与官方一致（RAW 211-225、230-302）；ASTARTES 三段一致（RAW 331-339，含“boltgun or tainted bolt pistol”限定）✓。
- 4 战略（IMPLACABLE、QUICKSILVER SPEED、FICKLE FATES、BLOOD FOR THE BLOOD GOD）＋4 交火（UNENDING BLOODSHED、MALIGNANT AURA、SICKENING CAPTIVATION、MUTABILITY AND CHANGE）＋4 装备（WARDED ARMOUR、MALEFIC BLADES、TAINTED ROUNDS、CHAOS TALISMANS）名单双向一致；除 R2 待定与 R3 措辞差异外正文与 fluff 一致（MALIGNANT AURA fluff“project an miasmic aura”为官方原文笔误，数据集一致）。

### R2 待定（不覆盖）：官方 PDF 正文与自身 PREVIOUS ERRATAS 矛盾（正文均为旧版，勘误未并入；数据集=现行正文）
1. **QUICKSILVER SPEED 第一段**：勘误（RAW 519-523）为“…is fighting **or retaliating**, worsen the Hit stat…”，现行正文（RAW 392-395）与数据集均只有“is fighting”。**含义差异（反击是否也恶化命中）**。
2. **FICKLE FATES 第一段**：勘误（RAW 529-534）在 Balanced 句后追加“； if the weapon already has that weapon rule (e.g. reaper chaincannon), it has the Relentless weapon rule.”，现行正文（RAW 409-412）与数据集均无（勘误引文自身带“.；”标点异常）。**含义差异（已有 Balanced 的武器改 Relentless）**。
3. **SOUL GORGE**：勘误（RAW 545-548）为“…but it incapacitated an enemy operative **or inflicted Critical Dmg** during that sequence…”，现行正文（RAW 17-19）与数据集均无“or inflicted Critical Dmg”。**含义差异（仅打暴伤是否也回血）**。
4. **SIPHON LIFE**：勘误（RAW 555-556）为“…at the start of the Resolve Attack Dice step, **you can** select one friendly…”，现行正文（RAW 34）与数据集均无“you can”。**含义差异（选目标是否可选）**。
如裁定按勘误，分别需替换：QUICKSILVER SPEED → strategy[1].text.en；FICKLE FATES → strategy[2].text.en；SOUL GORGE → operatives[1].abilities[1].text.en；SIPHON LIFE → operatives[3].abilities[0].text.en。

### ERRATA 核对
- ERRATA OCTOBER '26（UNLEASH DAEMON 首子弹点首句）已并入正文与数据集 ✓（RAW 501-504 vs 正文 RAW 67）。
- PREVIOUS ERRATAS 其余各条（IMPLACABLE、BLOOD FOR THE BLOOD GOD、MUTABILITY AND CHANGE、UNLEASH DAEMON 追加句、FAVOURED OF THE DARK GODS、INFERNAL PACT）均已并入 ✓（上列 4 条待定除外）。

### R3 措辞差异（不覆盖，记录）
1. Daemonic Aura：数据集“activation / counteraction”斜杠两侧空格，官方“activation/counteraction”（RAW 15）。
2. MALEFIC BLADES：数据集“have the following melee weapon for the battle:”多“for the battle”（官方 RAW 489-490 无）。
3. 令牌名大小写（官方 guide RAW 342-359；9 令牌集合双向一致：5×Mark of Chaos、Unleash Daemon、Tainted Rounds、Warded Armour、Grisly marker）。
4. 数据集 Marks of Chaos 五卡为展平行（“KHORNE Wrathful Onslaught This operative's…”），官方为卡片分栏（约定，无实质差异）。

### 问答
- 本 PDF 无 RULES COMMENTARY/问答节（ERRATA 后直接进入特工简介，grep 验证无 Q/A），数据集 faq=[] 正确。

### 其他
- archetypes: Security/Seek & Destroy ✓（RAW 236）；选军表（RAW 238-272、644-704）、特工简介与引语（RAW 576-636）非比对范围。
