# 官方比对：ratlings（Ratlings 拉特林小队）

官方档：`kt_data/official/ratlings.txt`（eng_02-12_kill_team_team_rules_ratlings…，pdf 17 页，last-modified 2026-11-27，含 ERRATA NOVEMBER '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES）
数据集：`kt_data/teams/ratlings.json`（source=merged，13 特工）

## 一行结论
比对条目数：约 78（13 特工全量＋1 阵营规则＋8 计谋＋4 装备＋10 令牌＋2 问答）｜数值不一致：0｜名单缺失：0｜文本滞后：0（1 条待定）｜措辞差异：4（1 处标点损伤已覆盖＋3 处改写记录）

## 武器面板小计：一致（13/13 特工；多档位：Sniper rifle mobile/stationary（各特工命中 2+/3+ 混合均逐一对应）、Suppressed sniper rifle mobile/stationary、Tankstopper rifle mobile/stationary）

## 明细

### 特工属性（13/13 一致）
Fixer 2/5"/5+/7/⌀25mm；Battlemutt 2/6"/5+/4/⌀25mm；Bullgryn 2/6"/4+/16/⌀40mm；Ogryn 2/6"/5+/16/⌀40mm；Big Shot 2/5"/5+/6/⌀28mm；Bomber 2/5"/4+/6/⌀25mm；Hardbit/Raider/Sneak/Sniper/Spotter/Stashmaster/Vox-Thief 2/5"/5+/6/⌀25mm。

### 武器面板逐件核对
- 全一致（含 PREVIOUS ERRATAS 已并入：Bomber/Spotter/Stashmaster/Vox-Thief 的 Sniper rifle (mobile) Hit 3+；Raider/Sneak 的 Suppressed (stationary) Devastating 2；(mobile) Hit 3+）；Explosive arsenal 5 3+ 4/5 R3 Blast 1", Heavy (Reposition only), Limited 1, Piercing 1, Saturate；Grenadier gauntlet 4 4+ 3/5 Blast 2"；Power maul 4 3+ 4/6 Shock；Ripper gun 4 3+ 4/5 R8 Punishing；Bite 4 3+ 2/4；Combat knife 3 3+ 3/5 Balanced；Tankstopper (stationary) 4 2+ 4/2 Devastating 4, Heavy, Piercing 1, Severe 等。

### 能力/动作（双向一致）
Munitorum Contacts、Target Designation、Early Warning、Beast、Shield、Brute（Ogryn/Bullgryn 两份）、Slow-witted（两份）、Bayonet Charge、Tripwire、Mine、Hunter、Lie in Wait、SLINGSHOT、Grappling Hook、Evade、SPOT、Light-fingered、Well Stocked、INTERCEPT COMMUNICATIONS 文本与官方一致（除 OPTICS 标点，见下）。

### 标点损伤（已覆盖）：OPTICS 两句连写
- 数据集：“…has the Lethal 5+ weapon rule This operative cannot perform this action…”缺句号；官方 RAW 218-219 为两句 → 覆盖修正 operatives[8].abilities[0].text.en（OPTICS）。

### 历史勘误差异（判定已废止，不覆盖，不记滞后）
- EARLY WARNING 首句：勘误版含“interrupt that activation/counteraction”；正文（RAW 10-11）与数据集、Wahapedia 均为“interrupt to use this rule” → 废止。
- SLINGSHOT：勘误版含“X is that point's height, rounded to the nearest inch (to a maximum of 5").”；正文（RAW 160-170）、数据集、Wahapedia 均无 → 废止。
- EVADE：勘误版为展开两句（且引文自身有“can immediately and perform”语病）；正文/数据集/Wahapedia 均为简版“you can interrupt and perform a free Dash action with this operative.” → 废止。
- PURLOINED RATIONS：勘误版含“if you haven't used the Lucky Round equipment during this activation”；正文（RAW 484-490）、数据集、Wahapedia 均无 → 废止。
- SCARPER：勘误删除句已不在正文与数据集 ✓（“once per turning point…final activation”句保留一致）。

### 待定（不覆盖）：TARGET DESIGNATION 第二句
- 正文（RAW 59-61）/数据集：“STRATEGIC GAMBIT. Select one enemy operative.”；PREVIOUS ERRATAS（RAW 540-542）第二句改为“Select one enemy operative **visible to this operative**.”；Wahapedia 现行转录取勘误版（grep 命中）。官方文档内部矛盾、两转录源各取一边 → 标待定。数据集位置：operatives[0].abilities[1].text.en。

### 措辞差异（不覆盖）
- SCARPER 第二段：数据集改写语序“you can perform a free Dash action with one friendly RATLING operative…”（官方 RAW 285-289 为“one friendly RATLING operative (excluding…) can perform a free Dash action”）——含义同。
- LARCENOUS：数据集“(taking precedence over…)”官方“(this takes precedence over…)”（RAW 408）。
- SHOOT AND HIDE 第二段（Nov '26 新增段）：数据集为改写版“Alternatively, use this firefight ploy while a friendly RATLING operative on Vantage terrain is shooting. When determining visibility for that action, ignore ramparts…”；官方 RAW 423-427“Alternatively, use this firefight ploy when a friendly RATLING operative is on Vantage terrain and is shooting. During that action, you can ignore ramparts less than 2" tall within its control range when determining visibility.”——内容已含（不滞后），仅措辞改写。

### 问答（已覆盖 2 条）
- PREVIOUS RULES COMMENTARIES 2 条（非 Firefight 阶段移动/部署仍可 Early Warning 中断；0CP 计谋换算与 BULLGRYN/OGRYN 名额关系）→ 覆盖层新增 2 条 append 至 faq。

### 令牌
- 10 令牌（Target Designation、Spot、Scarper、Early Warning、Explosive Arsenal、Evade、Optics、Tripwire marker、Lucky Round、Purloined Rations）与官方 MARKER/TOKEN GUIDE（RAW 295-309）双向一致。

### ERRATA NOVEMBER '26
- SHOOT AND HIDE 追加段已并入正文且数据集已含该内容（措辞改写，见上）✓。
