# 官方比对：plague-marines（Plague Marines 瘟疫战士）

官方档：`kt_data/official/plague-marines.txt`（eng_28-10_kill_team_team_rules_plague_marines…，pdf 11 页，last-modified 2026-10-22，含 RULES COMMENTARY OCTOBER '26、PREVIOUS ERRATAS）
数据集：`kt_data/teams/plague-marines.json`（source=merged，7 特工）

## 一行结论
比对条目数：约 40（7 特工全部武器/属性/能力＋3 阵营规则＋8 计谋＋4 装备＋1 问答）｜数值不一致：0｜名单缺失：0｜文本滞后：0（1 条待定）｜措辞差异：2

## 武器面板小计：一致（7/7 特工；多档位：Plasma pistol standard/supercharge；星号脚注 Poison*（8 处）与 *Toxic（4 处，Champion/Bombardier/Warrior 独立条目）均与官方一致；Icon Bearer 的 Plague knife 5 攻与 Warrior 的 4 攻区分正确）

## 明细

### 特工属性（7/7 一致）
全部 3APL/5"移动/3+豁免/⌀32mm；Champion 伤 15，其余 6 人伤 14（官方 RAW 21-26、33-38、53-58、74-79、87-92、104-108、120-124）。

### 武器面板逐件核对
- Champion：Plasma pistol (standard) 4 3+ 3/5 R8 Piercing 1；(supercharge) 4 3+ 4/5 R8 Hot, Lethal 5+, Piercing 1；Plague sword 5 3+ 4/5 Severe, Poison*, Toxic* ✓（RAW 40-42）。
- Bombardier：Boltgun 4 3+ 3/4；Fists 4 3+ 3/4 ✓（RAW 8-9）。
- Fighter：Bolt pistol 4 3+ 3/4 R8；Flail of Corruption 5 3+ 4/5 Brutal, Severe, Shock, Poison* ✓（RAW 60-61）。
- Heavy Gunner：Bolt pistol；Plague spewer 5 2+ 3/3 R7" Saturate, Severe, Torrent 2", Poison*；Fists ✓（RAW 28-30）。
- Icon Bearer：Bolt pistol；Plague knife 5 3+ 3/4 Severe, Poison* ✓（RAW 110-111）。
- Malignant Plaguecaster：Entropy 4 3+ 3/7 PSYCHIC, Range 7", Saturate, Severe, Poison*；Plague wind 6 3+ 2/3 PSYCHIC, Saturate, Severe, Torrent 1", Poison*；Corrupted staff 4 3+ 3/4 PSYCHIC, Severe, Shock, Stun, Poison* ✓（RAW 81-83）。
- Warrior：Boltgun 4 3+ 3/4 Toxic*；Plague knife 4 3+ 3/4 Severe, Poison* ✓（RAW 94-95）。
- 官方无数据集缺的武器/档位，反向亦无（Bolt pistol 已按勘误加入 Fighter/Heavy Gunner，两边都有）。

### 能力/动作（双向一致，除待定条）
Grenadier（blight grenades 版本，含 Toxic 提及）、*Toxic ×4、Grandfather's Blessing、FLAIL 1AP（含“For the purposes of action restrictions and the Astartes faction rule, this action is treated as a Fight action.”，此句在本 PDF 正文内存在，与 murderwing CARVING BLOW 情形不同，数据集一致 ✓）、Icon Bearer、Icon of Contagion、POISONOUS MIASMA 1AP、PUTRESCENT VITALITY 1AP（含勘误条件句）、Repulsive Fortitude 文本均与官方逐字一致。

### 阵营规则/计谋/装备（双向一致，除待定条）
- 3 阵营规则全在数据集：POISON（含 *Poison 武器规则全文）、DISGUSTINGLY RESILIENT（4+）、ASTARTES（含“You cannot select the same PSYCHIC ranged weapon more than once per activation.”勘误句）✓（RAW 152-205）。
- 4 战略（CONTAGION、LUMBERING DEATH、CLOUD OF FLIES、NURGLINGS）＋4 交火（VIRULENT POISON、SICKENING RESILIENCE、POISONOUS DEMISE、CURSE OF ROT）＋4 装备（PLAGUE BELLS、PLAGUE ROUNDS、BLIGHT GRENADES、POISON VENTS）名单双向一致、正文与 fluff 一致（BLIGHT GRENADES 武器表展平 4 4+ 2/4 Range 6", Blast 2", Saturate, Severe, Poison* ✓）。

### R2 待定（不覆盖）：官方 PDF 正文与自身 PREVIOUS ERRATAS 矛盾
- **VIRULENT POISON**：PREVIOUS ERRATAS（RAW 434-445）称改为“Select one of the following: • One enemy operative within 3\" of, or visible to and within 7\" of, that operative… • **Roll 2D6: if the result is 7+, one enemy operative within 7\" of that operative gains one of your Poison tokens…**”，现行正文（RAW 293-298）与数据集均只有第一项、无“Select one of the following:”与 2D6 选项——矛盾，标待定。**含义差异（多一个 2D6≥7 全程上毒选项）**，如裁定按勘误，需替换 firefight[0].text.en。

### ERRATA 核对
- PREVIOUS ERRATAS 其余各条（*TOXIC、GRANDFATHER'S BLESSING、PUTRESCENT VITALITY 条件、HEAVY GUNNER/FIGHTER 加 Bolt pistol、FLAIL、ICON OF CONTAGION、ASTARTES 第三句、POISON、POISON VENTS、POISONOUS DEMISE、CURSE OF ROT、CLOUD OF FLIES、CONTAGION 删首子弹点）均已并入现行正文与数据集 ✓（VIRULENT POISON 见 R2 待定）。

### 措辞差异（不覆盖，记录）
1. Grenadier：数据集“(see below)”，官方“(see right)”（RAW 15，版面指代词）。
2. 令牌：本 PDF 无 MARKER/TOKEN GUIDE 节（grep 验证），数据集 tokens=[] 正确（Poison tokens 等仅在规则文中提及）。

### 问答（已覆盖 1 条）
- RULES COMMENTARY OCTOBER '26（现行问答节）1 条：BOMBARDIER 发射 Blight grenade 时 *Toxic 仅对带 Poison token 的目标改伤 → 覆盖层 append ×1。

### 其他
- “Nurgle's number is 7…”注释（RAW 189-191）为风味文字，非比对范围；archetypes: Security/Seek & Destroy ✓（RAW 176）；选军表（RAW 178-188、501-517）非比对范围。
