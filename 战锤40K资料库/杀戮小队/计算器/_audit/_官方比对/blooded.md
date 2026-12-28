# 官方比对：blooded（Blooded 血裔）

官方档：`kt_data/official/blooded.txt`（eng_28-10_kill_team_team_rules_blooded…，pdf 14 页，last-modified 2026-10-23，含 ERRATA OCTOBER '26 与 PREVIOUS ERRATAS）
数据集：`kt_data/teams/blooded.json`（source=merged，13 特工）

## 一行结论
比对条目数：约 78（13 特工全部武器/属性/能力＋1 阵营规则＋8 计谋＋4 装备＋9 令牌＋1 文本段）｜数值不一致：0｜名单缺失：0｜文本滞后：0（1 条待定）｜措辞差异：3

## 武器面板小计：一致（13/13 特工全部武器面板一致；多档位：Plasma pistol standard/supercharge、Plasma gun standard/supercharge、Grenade launcher frag/krak、Long-las mobile/stationary；星号脚注 Blood Offering*、Stalk*、Shield* 均在数据集以独立能力条目呈现且文本一致）

## 明细

### 特工属性（13/13 一致）
全部 2APL/6"移动；Chieftain 5+/8/⌀25mm、Brimstone Grenadier 5+/7/⌀25mm、Butcher 5+/8/⌀25mm、Corpseman 5+/7/⌀25mm、Commsman 5+/7/⌀25mm、Enforcer 4+/9/⌀32mm、Flenser 5+/7/⌀25mm、Gunner 5+/7/⌀25mm、Ogryn 5+/16/⌀40mm、Sharpshooter 5+/7/⌀25mm、Thug 4+/7/⌀25mm、Trench Sweeper 4+/9/⌀25mm、Trooper 5+/7/⌀25mm（官方 RAW 14-299、LAYOUT 777-1046）。

### 武器面板逐件核对
- Chieftain：Autopistol 4 3+ 2/3 R8；Bolt pistol 4 3+ 3/4 R8；Boltgun 4 3+ 3/4；Laspistol 4 3+ 2/3 R8；Plasma pistol (standard) 4 3+ 3/5 R8 Piercing 1；(supercharge) 4 3+ 4/5 R8 Hot, Lethal 5+, Piercing 1；Bayonet 3 3+ 2/3；Chainsword 4 3+ 4/5；Improvised blade 4 3+ 2/3；Power weapon 4 3+ 4/6 Lethal 5+（LAYOUT 781-790）。✓
- Brimstone Grenadier：Diabolyk bomb 4 3+ 4/3 R6" Blast 2", Devastating 2, Limited 1, Heavy (Reposition only), Piercing 1, Saturate；Lasgun 4 4+ 2/3；Bayonet 3 4+ 2/3（LAYOUT 811-814）。✓
- Butcher：Power weapon & cleaver 4 3+ 4/6 Ceaseless, Lethal 5+, Blood Offering*（LAYOUT 832）。✓
- Corpseman：Lasgun 4 4+ 2/3；Bayonet 3 4+ 2/3；Stimm needle 3 5+ 1/4 Lethal 5+（LAYOUT 847-849）。✓
- Commsman：Lasgun 4 4+ 2/3；Bayonet 3 4+ 2/3（LAYOUT 885-886）。✓
- Enforcer：Bolt pistol 4 3+ 3/4 R8；Power fist 4 4+ 5/7 Brutal（LAYOUT 906-907）。✓
- Flenser：Skinning blades 4 3+ 3/4 Ceaseless, Stalk*（LAYOUT 925）。✓
- Gunner：Flamer 4 2+ 3/3 R8 Saturate, Torrent 2"；Grenade launcher (frag) 4 4+ 2/4 Blast 2"；Grenade launcher (krak) 4 4+ 4/5 Piercing 1；Meltagun 4 4+ 6/3 R6 Devastating 4, Piercing 2；Plasma gun (standard) 4 4+ 4/6 Piercing 1；(supercharge) 4 4+ 5/6 Hot, Lethal 5+, Piercing 1；Bayonet 3 4+ 2/3（LAYOUT 943-949）。✓
- Ogryn：Power maul & mutant claw 4 3+ 5/6 Rending, Shock（LAYOUT 961）。✓
- Sharpshooter：Long-las (mobile) 4 3+ 3/4；(stationary) 4 2+ 3/3 Devastating 1, Heavy (Dash only), Silent；Bayonet 3 4+ 2/3（LAYOUT 982-984）。✓
- Thug：Heavy club 4 3+ 4/4 Brutal（LAYOUT 1000）。✓
- Trench Sweeper：Shotgun 4 3+ 3/3 R6；Bayonet & shield 3 3+ 2/3 Shield*（LAYOUT 1017-1018）。✓
- Trooper：Lasgun 4 4+ 2/3；Bayonet 3 4+ 2/3（LAYOUT 1037-1038）。✓
- 官方无数据集缺的武器/档位，反向亦无。

### 能力/动作（除 R2 外双向一致）
Blooded Icon、Lead With Strength、Unholy Sustenance、Blood Offering、Grenadier、Explosive Demise、STIMMS 1AP、SIGNAL 1AP（SUPPORT.）、SACRILEGIOUS ACTUATION 1AP、Regular Dosage、STIMM Rules（三种子弹点展平）、ENFORCE 1AP、*Stalk、Wretched、Camo Cloak、A Name Whispered In Blood、Avalanche of Muscle、Chem-enhanced、Brute、Slow-witted、Tough、*Shield、Shielding、Group Activation 文本均与官方逐字一致（子弹点在数据集展平，无实质差异）。

### R1 实质不一致（已覆盖 2 条）
1. **Gruelling Disciplinarian 缺第一个子弹点**：数据集 operatives[5]（Traitor Enforcer）abilities[0] 只有第二个子弹点（activated within 6"…until the end of its activation…）；官方现行正文有两个子弹点（RAW 99-106、LAYOUT 909-916），第一个为"Whenever a friendly BLOODED operative is within 6" of this operative, you can ignore any changes to that operative's stats from being injured (including its weapons' stats)."。缺失整条效果（常驻忽略负伤修正）→ 覆盖层替换 abilities[0].text.en 为官方两子弹点全文。注：PREVIOUS ERRATAS（RAW 580-585）记录第二个子弹点为追加条目，现行正文两条并存。
2. **阵营规则 BLOODED 首句误植**：数据集 faction_rules[0].text.en 首句作"**he** Blooded seek to earn…"（丢首字母 T）；官方"The Blooded seek to earn the favour of malign warp entities…"（RAW 303-306）。其余段落与官方一致 → 覆盖层替换为官方全文（RAW 303-329、LAYOUT 1088-1108，含 3 个获得子弹点、STRATEGIC GAMBIT 段、Accurate 1/GAZE 段）。

### R2 待定（不覆盖）：官方 PDF 正文与自身历史勘误记录矛盾
- **GLORY KILL**：现行正文首句"Select one enemy operative."（RAW 420）；PREVIOUS ERRATAS（RAW 568-571）称首句改为"Select one enemy operative visible to a friendly BLOODED operative."。正文未含该限定——正文与勘误记录矛盾（勘误未并入正文），无法判定适用版本，标待定。**含义差异（目标须可见）**，如裁定按勘误，需替换 strategy[0].text.en 首句。

### ERRATA 核对
- ERRATA OCTOBER '26 两条均已并入数据集：SLOW-WITTED"…(excluding Breach and Operate Hatch)."（RAW 550-552）✓；TOUGH 末句"This isn't cumulative with the Fortified STIMM rule (see CORPSEMAN)."（RAW 555-556）✓。
- PREVIOUS ERRATAS 其余各条（TEAM SELECTION 加 CORPSEMAN、DARK FAVOUR 追加句、BITTER DEMISE、EXPLOSIVE DEMISE、LEAD WITH STRENGTH、GRUELLING DISCIPLINARIAN 追加子弹点）均已并入现行正文与数据集 ✓（GLORY KILL 见 R2 待定）。

### 措辞差异（不覆盖，记录）
1. 令牌名大小写：数据集 9 个令牌名首字母大写化（"Blooded Token"、"Under The Gaze of The Gods Token"），官方 MARKER/TOKEN GUIDE 作"Blooded token"、"Under the Gaze of the Gods token"（RAW 398-413）。名称字段覆盖层不可修，记录。
2. 数据集 faction_rules[0] 获得令牌子弹点用"-"前缀，官方"•"（展平约定，无实质差异）。
3. 数据集 Shielding/STIMM Rules 等多子弹点能力展平为连排句（约定，无实质差异）。

### 问答
- 本 PDF 无 RULES COMMENTARY 问答节；数据集 faq=[] 正确。

### 其他
- archetypes: Seek & Destroy/Infiltration ✓（RAW 332、723-726）。
- 杀 team 构成表（RAW 334-371、674-722）与特工简介（RAW 586-667）为选军/背景信息，数据集无此节，非比对范围。
- 9 令牌与官方 MARKER/TOKEN GUIDE 双向一致（除上述大小写）。
