# 官方比对：scout-squad（Scout Squad 侦察小队）

官方档：`kt_data/official/scout-squad.txt`（eng_02-12_kill_team_team_rules_scout_squad…，pdf 14 页，last-modified 2026-11-27，含 ERRATA APRIL '26、PREVIOUS ERRATAS；无 RULES COMMENTARY 节）
数据集：`kt_data/teams/scout-squad.json`（source=merged，6 特工）

## 一行结论
比对条目数：约 55（6 特工全量＋10 阵营规则条目＝主规则＋9 选项＋8 计谋＋4 装备＋8 令牌）｜数值不一致：0｜名单缺失：0（Forward Scouting 9 个选项均在数据集，为拆分条目）｜文本滞后：0（5 条历史勘误差异，判定已废止）｜措辞差异：2（1 处实质文字损伤已覆盖）

## 武器面板小计：一致（6/6 特工；多档位：Heavy bolter focused/sweeping、Missile launcher frag/krak、Sniper rifle mobile/stationary）

## 明细

### 特工属性（6/6 一致）
Sergeant 3/6"/4+/11/⌀28mm；其余 2/6"/4+/10/⌀28mm。

### 武器面板逐件核对
- 全一致（含 APR '26 勘误已并入：Hunter/Warrior Combat blade Dmg 4/5；Sniper rifle (stationary) Heavy (Dash only)；Heavy Gunner 的 Heavy Weapon Bipod 规则随装备删除移入特工卡）；Astartes shotgun 4 2+ 4/4 R6；Heavy bolter (focused) 5 3+ 4/5 Heavy (Dash only), Piercing Crits 1；(sweeping) 4 3+ 4/5 + Torrent 1"；Missile launcher (frag) 4 3+ 3/5 Blast 2", Heavy (Dash only)；(krak) 4 3+ 5/7 Heavy (Dash only), Piercing 1。

### 能力/动作（双向一致）
Guidance and Experience、Astartes、Heavy Weapon Bipod、Grapnel Launcher、Grapnel Assault、Camo Cloak、OPTICS、TRACK ENEMY、AUSPEX SCAN、Adaptive Equipment 文本逐字一致。

### 阵营规则（拆分条目逐字一致）
数据集把 FORWARD SCOUTING 拆为 10 条（主规则＋9 选项）：fr[0] 主规则（导语＋选六项规则＋示例句，RAW 215-230）、fr[1] Redeploy (1)、fr[2] Reposition (2)、fr[3] Trip Alarm (2)（含勘误后文本）、fr[4] Booby Trap (1)、fr[5] Tactical Manoeuvre (1)、fr[6] Diversion (1)、fr[7] Devise Plan (1)、fr[8] Designate Target (1)、fr[9] Spy (1)——与官方正文（RAW 147-181、265-281）逐字一致 ✓（与 pathfinders MARKERLIGHTS 同为转录拆分产物，但内容完整，无需覆盖；拆分产物记于此）。

### 实质文字损伤（已覆盖 1 条）
- COMBAT BLADE（equipment.faction[2]）：数据集“…use the better version. Combat blade NAME ATK HIT DMG Combat blade 3 3+ 4/5”重复行名/散排表头 → 覆盖修正为官方引导句＋表头＋一行数据（RAW 410-416）。

### 历史勘误差异（判定已废止，不覆盖，不记滞后；Wahapedia 现行转录均同正文，grep 验证）
1. EMBOLDENED ASPIRANT：勘误版含“at the end of the Roll Attack Dice step after any re-rolls”；正文（RAW 382）与数据集仅“after any re-rolls”。
2. AMBUSH 第二条子弹：勘误版“ranged weapons have the Ceaseless…”；正文（RAW 260-261）与数据集为“weapons have the Ceaseless…”。
3. STEALTH RELOCATION：勘误版含“and/or you can change its order”；正文（RAW 345-349）与数据集无，且正文另有“You cannot use this ploy during the first turning point.”（勘误版无此句）。
4. TRACK ENEMY：勘误版“Select one **expended** enemy operative…”；正文（RAW 109）与数据集无 expended。
5. COMBAT BLADES：勘误版含第二段 Combat knife 4 3+ 4/5 表；正文（RAW 410-416）改为“use the better version”概说，数据集同正文。

### 计谋/装备
- 4 战略（GUERRILLA ENGAGEMENT、AMBUSH、ADAPTABLE TRAINING、STEALTH RELOCATION）＋4 交火（ASTARTES TRAINING、RAW PHYSIOLOGY、EMBOLDENED ASPIRANT、COVERT POSITION）正文与 fluff 逐字一致 ✓。
- 4 装备（CAMO CLOAK、TARGETING OCULARS、COMBAT BLADE、TACTICAL VOX-LINK）名单双向一致；ERRATA APRIL '26（Heavy Weapon Bipod 装备删除并移入特工卡、Tactical Vox-link 新增）已并入正文且数据集一致 ✓。

### 措辞差异（不覆盖）
- equipment.faction[2].name.en=“COMBAT BLADE”：官方卡头为“COMBAT BLADES”（RAW 406）；覆盖层不支持名称替换，记于此。

### 问答
- 本 PDF 无 RULES COMMENTARY 节；数据集 faq=[] 正确。

### 令牌
- 8 令牌（Designate Target、Track Enemy、Auspex Scan、Trip Alarm marker、Optics、Booby Trap marker、Smoke Grenade、Stun Grenade）与官方 MARKER/TOKEN GUIDE（RAW 283-298）双向一致。
