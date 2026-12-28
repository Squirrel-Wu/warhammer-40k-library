# 官方比对：canoptek-circle（Canoptek Circle 坎诺普克环阵）

官方档：`kt_data/official/canoptek-circle.txt`（eng_28-10_kill_team_team_rules_canoptek_circle…，pdf 15 页，last-modified 2026-10-23，含 ERRATA OCTOBER '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES、DESIGNER'S COMMENTARY）
数据集：`kt_data/teams/canoptek-circle.json`（source=merged，5 特工）

## 一行结论
比对条目数：约 47（5 特工全部武器/属性/能力＋1 阵营规则＋8 计谋＋4 装备＋7 令牌＋10 问答）｜数值不一致：0｜名单缺失：0｜文本滞后：1（MOLECULAR BREACH 损坏占位“$19”，已覆盖）｜措辞差异：5

## 武器面板小计：一致（5/5 特工；多档位：Tremorglaive part matter/quake/sweep、Tesla caster focused/living lightning、Twin gauss reapers focused/sweeping；星号脚注 Dimensional Banishment* 以独立能力呈现且一致）

## 明细

### 特工属性（5/5 一致）
Geomancer 3/6"/3+/14/⌀50mm；Accelerator/Reanimator/Warrior 2/7"/4+/7/⌀28mm；Tomb Crawler 2/5"/3+/18/⌀50mm（官方 RAW 33-39、51-57、85-91、99-105、178-184；LAYOUT 822-846、993-1035）。

### 武器面板逐件核对
- Geomancer：Tremorglaive (part matter) 4 3+ 4/5 Piercing 1, Piercing Crits 2；(quake) 5 3+ 1/2 Blast 2", Seek Light, Stun；(sweep) 4 4+ 4/5 Severe, Shock, Stun ✓（RAW 42-44；quake 的 5/1-2 已含 PREVIOUS ERRATA 修订）。
- Accelerator：Spark 4 4+ 2/3 R4" Piercing 1；Claws & spark 3 4+ 3/4 Lethal 5+, Stun ✓（RAW 30-31）。
- Reanimator：Atomiser beam 4 4+ 3/4 R6" Lethal 5+；Claws & tail 4 4+ 3/4 ✓（RAW 82-83）。
- Warrior：Gauss scalpel 4 4+ 2/3 Piercing 1；Tesla caster (focused) 4 4+ 2/3；(living lightning) 4 4+ 2/3 Blast 2"；Claws & tail 3 4+ 3/4 ✓（RAW 94-97；atk 已含勘误 4/3 修订）。
- Tomb Crawler：Transdimensional isolator 5 4+ 5/6 Dimensional Banishment*；Twin gauss reapers (focused) 5 4+ 4/5 Piercing 1, Severe；(sweeping) 4 4+ 4/5 Piercing 1, Severe, Torrent 1"；Claws 4 4+ 4/4 ✓（RAW 169-172）。
- 官方无数据集缺的武器/档位，反向亦无。

### 能力/动作
- 名单双向一致：Obelisk Node Control、GEOMANTIC DISTURBANCE 1AP、CANOPTEK CONTROL 1AP、MOLECULAR BREACH 1AP、OVERCHARGE 1AP、CRANIAL OVERLOAD 1AP、Reanimate、NANOSCARAB BEAM 1AP、Aggressive Defence、Expendable Construct、A Ceaseless Scuttling、*Dimensional Banishment、Weapon Sentinel、Steadfast。
- **R1 损坏（已覆盖）**：MOLECULAR BREACH 数据集 text.en 为“$19”（转录解析失败占位）→ 按官方现行正文（RAW 60-80、LAYOUT 866-880）整段替换。
- 其余文本逐字一致（Reanimate 与 RAW 133-149 一致；PREVIOUS ERRATA 版本多一个“then”（RAW 538），正文无，数据集=正文，无实质差异）。

### R2 待定（不覆盖）：正文与勘误记录矛盾
1. **CANOPTEK CONTROL 末句**：现行正文“…for free; it cannot move more than or be removed and set up more than 2\" during that action.”（RAW 23-25、LAYOUT 856-858，语句本身不通顺）；PREVIOUS ERRATAS（RAW 515-518）称末句改为“during that action, it cannot move more than 2\", or must be set up wholly within 2\" if it’s removed and set up again.”——数据集=勘误版。两种读法实际效果相同（移动≤2\"、移出重置≤2\"），无法判定正文意图，标待定。
2. **DIMENSIONAL BANISHMENT**：ERRATA OCTOBER '26（RAW 480-485）称首句改为“…if you inflicted damage or retained any critical successes, **if the target wasn’t incapacitated,** roll 2D6: […]”，现行正文（RAW 173-174）与数据集均无该插入句——最新勘误未并入正文，无法判定适用版本，标待定。**含义差异（对已 incapacitated 目标不再掷骰）**，如裁定按勘误，需替换 operatives[4].abilities[0].text.en。

### 计谋/装备
- 4 战略（HYPERSHIELDING、CRYPTOGRAVITIC REPULSION、TRANSDYNAMIC AMPLIFICATION、SOULDRAIN）＋4 交火（SHIELD FLARE、NODAL RESPONSE、ANIMATE OBELISK NODES、SACRIFICIAL THRALL）＋4 装备（MATRIX MANIPULATOR、NANOSCARAB CASKETS、AWAKENED OBELISK NODES、PHASE SHIFTER）名单双向一致、正文与 fluff 一致。
- 阵营规则 OBELISK NODE MATRIX 五段（含 2 子弹点、MATRIX 创建段）与官方一致（RAW 279-300、225-237）✓。

### 措辞差异（不覆盖，记录）
1. CANOPTEK CONTROL 首句：数据集“one friendly CANOPTEK operative”，官方“one friendly CANOPTEK CIRCLE CANOPTEK operative”（RAW 17-18）。实际成员集相同（队内 CANOPTEK 关键词特工均属 CANOPTEK CIRCLE）。
2. Obelisk Node Control：数据集缺括注“(see Obelisk Node Matrix faction rule)”（RAW 47）。
3. Expendable Construct：数据集“‘ escape ’”引号内空格（官方“‘escape’”，RAW 195）；“nonincapacitated”vs 官方“non-incapacitated”（RAW 200）。
4. SOULDRAIN fluff：数据集“an ener vating leeching”词中空格（官方“an enervating”，RAW 318-319）；正文“activation / counteraction”斜杠两侧空格（官方“activation/counteraction”，RAW 328）。
5. 令牌名大小写（官方 guide RAW 247-255；7 令牌集合双向一致，含 Obelisk Node Matrix template）。

### ERRATA 核对
- ERRATA OCTOBER '26 仅 DIMENSIONAL BANISHMENT 一条（见 R2-2 待定）。
- PREVIOUS ERRATAS 各条（OBELISK NODE MATRIX、SACRIFICIAL THRALL、ANIMATE OBELISK NODES、TREMORGLAIVE (QUAKE)、OBELISK NODE CONTROL、CANOPTEK CONTROL（见 R2-1）、NANOSCARAB BEAM、REANIMATE、TOMB CRAWLER wounds 18、DIMENSIONAL BANISHMENT 旧版、TESLA CASTER atk、EXPENDABLE CONSTRUCT、AGGRESSIVE DEFENCE、CLAWS & TAIL atk 3、GAUSS SCALPEL 2/3）均已并入现行正文与数据集 ✓。

### 问答（已覆盖 10 条）
- PREVIOUS RULES COMMENTARIES 10 条全收（20mm 宽线、标记不受地形影响但不可穿墙、控制判定不用 GEOMANCER APL、Nodal Response 被取消时 CP 处理、MATRIX 不隔墙测量、三 WARRIOR 全灭仍可再部署、再部署算新特工、隔墙不可量距、Matrix Manipulator 量测展开形、Dimensional Banishment 不设 Reanimation token）→ 覆盖层 append ×10。

### 其他
- DESIGNER'S COMMENTARY（RAW 741-818）为设计者随笔，非问答，不入 faq。
- archetypes: Recon/Security ✓（RAW 258）；选军表（RAW 260-275、696-713）、特工简介（RAW 636-687）非比对范围。
