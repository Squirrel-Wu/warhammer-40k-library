# 官方比对：vespid-stingwings（Vespid Stingwings 胡蜂突击队）

官方档：`kt_data/official/vespid-stingwings.txt`（eng_28-10_kill_team_team_rules_vespid_stingwings…，pdf 16 页，last-modified 2026-10-22，含 ERRATA OCTOBER '26、RULES COMMENTARY OCTOBER '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES）
数据集：`kt_data/teams/vespid-stingwings.json`（source=merged，7 特工）；已有覆盖层 3 条（Evasive Drone、AERIAL GUIDANCE、SKYTORCH ASSAULT 追加）——逐字核对：三条正文均与官方现行正文一致 ✓（AERIAL GUIDANCE 1AP、SKYTORCH ASSAULT 2AP 的 AP 消耗也与官方一致）。

## 一行结论
比对条目数：约 62（7 特工全量＋3 阵营规则＋8 计谋＋4 装备＋5 令牌＋3 问答＋1 武器规则脚注）｜数值不一致：0｜名单缺失：1（已覆盖）｜文本滞后：0（2 条历史勘误差异，判定已废止）｜措辞差异：0

## 武器面板小计：一致（7/7 特工；多档位：Neutron rail rifle standard/aimed、Flamer standard/skytorch）

## 明细

### 特工属性（7/7 一致）
Strain Leader 2/6"/5+/10/⌀28mm；Oversight Drone 2/8"/2+/5/⌀25mm；Longsting/Skyblast/Swarmguard/Warrior 2/6"/5+/9/⌀28mm；Shadestrain 2/6"/3+/9/⌀28mm。

### 武器面板逐件核对
- 全一致：Neutron blaster（Strain Leader 3+ / Warrior 4+，数据集两处命中正确）；Neutron rail rifle (standard) 4 4+ 4/4 Devastating 2, Neutron Fragment*；(aimed) 4 3+ 4/4 + Heavy (Dash only), Lethal 5+；Neutron sting 4 4+ 3/3 R8 Devastating 2；Neutron grenade 4 4+ 3/3 R6 Blast 2", Devastating 2, Limited 1, Saturate；Neutron grenade launcher 4 4+ 3/3 Blast 2", Devastating 2, Neutron Bombardment*；Flamer (standard) 4 2+ 3/3 R8 Saturate, Torrent 2"；(skytorch) 4 2+ 3/3 Saturate, Torrent 0", Skytorch*（无射程，正确）；Ram 3 5+ 1/2；Claws 3 4+ 3/4。

### 名单缺失（已覆盖）：*Skytorch 武器规则脚注
- 官方 Swarmguard 卡有 *Skytorch 脚注（RAW 149-157：仅限 Skytorch Assault 动作使用、torch zone 定义、28mm Skytorch marker 暂放、Torrent 0" 说明等），两转录源与数据集均无（op[5].abilities 只有 SKYTORCH ASSAULT）。
- 处理：覆盖层新增 1 条 append 至 operatives[5].abilities（条目名 * Skytorch，kind=ability，沿用数据集同类脚注口径），正文官方逐字。

### 计谋/装备
- 4 战略（HARDENED EXOSKELETON、AERIAL AGILITY、AIRBORNE PREDATORS、STING）＋4 交火（OCELLI、DARTING FLIGHT、NEUTRON OVERLOAD、VICIOUS VENOM）＋4 装备（NEUROSTIMULANT、CONVERGENCE STIMULANT、ACCELERANT STIMULANT、AGGRESSION STIMULANT）正文与 fluff 逐字一致；历次勘误（AERIAL AGILITY、AIRBORNE PREDATORS、STING、OCELLI、NEUTRON CHARGE、COMMUNION 第 2/3 条、COMMUNION HELM）均已并入正文且数据集一致 ✓。

### 历史勘误差异（判定已废止，不覆盖，不记滞后）
- AERIAL GUIDANCE 第二句：PREVIOUS ERRATAS（RAW 486-492）作“…operative **visible to and** within 6" of this operative…”；现行正文（RAW 76-79）与数据集（含旧覆盖条目）均无“visible to and”。Wahapedia 现行转录亦同正文（旧覆盖即取自 Wahapedia）→ 判定废止。
- COMMUNION 第二段：PREVIOUS ERRATAS（RAW 512-517）作“In the Ready step of each Strategy phase, **remove all Communion points from the previous turning point, then** you gain D3 Communion points…”；现行正文（RAW 254-255）与数据集均无该从句。Wahapedia 现行转录亦同正文（grep 验证）→ 判定废止。

### 问答（已覆盖 3 条）
- RULES COMMENTARY OCTOBER '26 1 条（Ocelli 不影响瞄准线）＋PREVIOUS RULES COMMENTARIES 2 条（8\" 内无敌人仍需 Communion point 才能打 8\" 外目标；torch zone 绕 intervening Wall 弯折）→ 覆盖层新增 3 条 append 至 faq。

### 令牌
- 5 令牌（Neutron Fragment token、Neutron Fallout marker、Neutron Grenade token、Skytorch marker、Communion point token）与官方 MARKER/TOKEN GUIDE（RAW 309-317）双向一致。

### ERRATA OCTOBER '26
- 两条（COMMUNION 第 3 条补“Breach”；COMMUNION HELM 第二条“one other friendly”）均已并入正文且数据集一致 ✓。
