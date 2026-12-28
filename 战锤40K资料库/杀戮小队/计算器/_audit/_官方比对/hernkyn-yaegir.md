# 官方比对：hernkyn-yaegir（Hernkyn Yaegirs 亨肯远征者）

官方档：`kt_data/official/hernkyn-yaegir.txt`（eng_02-12_kill_team_team_rules_hernkyn_yaegirs…，pdf 13 页，last-modified 2026-11-27，含 ERRATA NOVEMBER '26 与 PREVIOUS ERRATAS）
数据集：`kt_data/teams/hernkyn-yaegir.json`（source=merged，8 特工）

## 一行结论
比对条目数：约 42（8 特工全部武器/属性/能力＋2 阵营规则＋8 计谋＋4 装备＋9 令牌）｜数值不一致：0｜名单缺失：0｜文本滞后：0（1 条待定）｜措辞差异：5；无覆盖层（无实质不一致、无问答节）

## 武器面板小计：一致（8/8 特工；多档位：Bolt shotgun short/long、APM launcher armour piercing/breaching/high explosive、Magna-coil rifle concealed/mobile/stationary；星号脚注 Bipod*、Concealed Position* 以独立能力呈现且一致；同名武器数值差异均正确：Theyn 的 Bolt revolver/Plasma knife 3+ 与 Warrior 的 4+ 区分无误）

## 明细

### 特工属性（8/8 一致）
全部 2APL/5"移动/4+豁免/⌀28mm；Theyn 伤 9，其余 8（官方 RAW 17-23、34-40、55-61、76-81、98-104、117-123、139-144、156-163）。

### 武器面板逐件核对
- Theyn：Bolt revolver 4 3+ 3/5 R8；Bolt shotgun (short range) 4 3+ 4/4 R6；(long range) 4 5+ 2/3（勘误伤 2/3 ✓）；Plasma knife 4 3+ 3/5 Lethal 5+ ✓（RAW 42-45）。
- Bladekyn：Throwing plasma knife 4 3+ 3/5 R6" Lethal 5+, Limited 1, Silent；Dual plasma knives 4 3+ 3/5 Ceaseless, Lethal 5+ ✓（RAW 8-9）。
- Bombast：Wroughtlock revolvers 4 3+ 3/5 R9" Ceaseless, Lethal 5+；Fists 3 4+ 2/3 ✓（RAW 63-64）。
- Gunner：APM launcher (armour piercing) 5 4+ 4/5 Heavy (Reposition only), Piercing 1, Bipod*；(breaching) 5 4+ 3/5 Blast 2"…；(high explosive) 5 4+ 2/4 Blast 3"…；Fists ✓（RAW 25-28）。
- Ironbraek：Bolt revolver 4 4+ 3/5 R8；Entrencher 3 4+ 3/4 ✓（RAW 125-126）。
- Riflekyn：Magna-coil rifle (concealed) 4 2+ 3/3 Devastating 3, Heavy, Piercing 1, Silent, Concealed Position*；(mobile) 4 3+ 3/4 Heavy (Reposition only), Piercing 1；(stationary) 4 2+ 3/3 Devastating 3, Heavy, Piercing 1；Fists ✓（RAW 83-87）。
- Tracker：SiNR handbow 4 4+ 3/5 Silent；Throwing hatchet 4 3+ 3/5 R6" Limited 1, Rending, Silent；Hatchet 4 3+ 4/5 ✓（RAW 146-148）。
- Warrior：Bolt revolver 4 4+ 3/5 R8；Bolt shotgun short/long；Fists；Plasma knife 4 4+ 3/5 Lethal 5+ ✓（RAW 106-110）。
- 官方无数据集缺的武器/档位，反向亦无。

### 能力/动作（双向一致）
Stalker、Irrepressible Hardiness、*Bipod、Veteran Adventurer、Outright Conviction、Wroughtlock Negotiation、Brazen Killer、*Concealed Position、Weavewërke Cloak（两子弹点展平）、Intrepid（两子弹点展平）、Minefield、HY-Pex Mines、Pan Spectral Visor（两子弹点展平）、Tracker 文本均与官方逐字一致（RAW 10-15、29-32、46-53、65-73、88-96、111-115、127-136、149-155）。

### 阵营规则/计谋/装备（双向一致）
- RESOURCEFUL（含点数表展平与两个花费子弹点，RAW 209-222、164-174）✓；DAUNTLESS EXPLORERS ✓（RAW 178-187）。
- 4 战略（HIDDEN ENGAGEMENT、MASTERFUL BLADEWORK、TOUGH SURVIVALISTS、IN POSITION）＋4 交火（STURDY、BONDS THAT BIND、NO KIN LEFT BEHIND、STALWART DEFENCE）＋4 装备（PLASMA KNIVES、STABILISED BOLT SHELLS、FIRESTORM BOLT SHELLS、KV-CERAMIDE UNDERSUIT）名单双向一致、正文与 fluff 一致（STALWART DEFENCE 三个“During that action”子弹点展平，删除的第三子弹点“Worsen the Hit stat…”两边均无 ✓；PLASMA KNIVES 表展平 Plasma knife 3 4+ 3/5 Lethal 5+ ✓）。

### R2 待定（不覆盖）：官方 PDF 正文与自身 PREVIOUS ERRATAS 矛盾
- **RESOURCEFUL 点数表**：PREVIOUS ERRATAS（RAW 439-444）称表改为三行（5+→2、1-4→1、**0-2→0**），现行正文（RAW 220-222）与数据集均只有两行（5+→2、1-4→1），缺“0-2→0”行——矛盾，标待定。**含义差异（场外特工极少时是否 0 点）**；且勘误行“1-4”与“0-2”区间重叠，疑有转录合并，无法判定适用版本。如裁定按勘误，需替换 faction_rules[0].text.en 中表格行。

### ERRATA 核对
- ERRATA NOVEMBER '26（HIDDEN ENGAGEMENT 措辞统一）已并入正文（RAW 432-437 vs 正文 276-281）✓。
- PREVIOUS ERRATAS 其余各条（MINEFIELD、VETERAN ADVENTURER、BOLT SHOTGUN 伤 2/3、IN POSITION、MASTERFUL BLADEWORK、STALWART DEFENCE、PLASMA KNIVES、STABILISED BOLT SHELLS）均已并入 ✓（RESOURCEFUL 表见 R2 待定）。

### 措辞差异（不覆盖，记录）
1. HIDDEN ENGAGEMENT：数据集“If one of its weapons already has Ceaseless, it has both Ceaseless and Balanced.”为旧转述；官方现行正文（含 NOVEMBER '26 勘误后）“if a weapon already has that weapon rule, it has the Ceaseless and Balanced weapon rules.”（RAW 279-281）。含义同。
2. Minefield：数据集“HY-Pex mines (see right)”，官方“(see below)”（RAW 127，版面指代词）。
3. 武器/装备名“Plasma Knife”（数据集 Theyn/Warrior 武器与 PLASMA KNIVES 表）vs 官方“Plasma knife”（RAW 45、110、405）——名称字段，覆盖层不可修。
4. 令牌名大小写（官方 guide RAW 249-269；9 令牌集合双向一致：Outright Conviction、Throwing Plasma Knife、Throwing Hatchet、Resourceful points (Values 1 & 2)、Fallen Kin marker、Minefield marker、HY-Pex Mine marker、Stabilised/Firestorm Bolt Shells）。

### 问答
- 本 PDF 无 RULES COMMENTARY/问答节（grep 验证），数据集 faq=[] 正确。

### 其他
- archetypes: Infiltration/Seek & Destroy ✓（RAW 190）；选军表（RAW 192-205、568-590）、特工简介与引语（RAW 501-615）非比对范围。
