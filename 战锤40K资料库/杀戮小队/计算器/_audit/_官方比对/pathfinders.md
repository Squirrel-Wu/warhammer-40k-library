# 官方比对：pathfinders（Pathfinders 探路者）

官方档：`kt_data/official/pathfinders.txt`（eng_02-12_kill_team_team_rules_pathfinders…，pdf 16 页，last-modified 2026-11-27，含 ERRATA NOVEMBER '26 与 PREVIOUS ERRATAS）
数据集：`kt_data/teams/pathfinders.json`（source=merged，16 特工）

## 一行结论
比对条目数：约 96（16 特工全部武器/属性/能力＋4 阵营规则＋8 计谋＋4 装备＋12 令牌＋2 文本段）｜数值不一致：0｜名单缺失：1（阵营规则拆分产物，见 R1）｜文本滞后：0（2 条待定）｜措辞差异：4

## 武器面板小计：一致（16/16 特工全部武器面板一致，含多档位：Marksman rail rifle standard/dart、Ion rifle standard/overcharge、Burst cannon focused/sweeping；星号脚注无）

## 明细

### 特工属性（16/16 一致）
- Shas'ui 2/6"/5+/8/⌀25mm；Shas'la、Comms、Drone Controller、Medic、Transpectral、Assault Grenadier、Weapons Expert、Marksman 2/6"/5+/7/⌀25mm；Blooded 2/6"/5+/8/⌀25mm；MB3 3/6"/4+/12/⌀32mm；MV1/MV4/MV7/MV31/MV33 2/6"/4+/7/⌀32mm。均与官方一致（官方 RAW 21-26, 62-67, 82-84, 95-102, 115-119, 134-138, 147-152, 171-176, 184-189, 199-205, 218-228, 235-247, 254-273, 280-300, 310-325, 336-355；LAYOUT 960-1316）。
- Shas'ui 枪托 4+（区别于其余特工的 5+）数据集正确（官方 LAYOUT 965）。

### 武器面板逐件核对
- 全部一致：Fusion grenade 4 3+ 4/3 Range 6", Devastating 2, Limited 1, Piercing 2, Saturate；Pulse carbine 4 4+ 4/5；Suppressed pulse carbine 4 3+ 4/5 Silent；Bionic arm 3 4+ 3/4；Marksman rail rifle (standard) 4 3+ 4/4 Devastating 2, Lethal 5+, Piercing 1；(dart round) 4 3+ 3/4 Piercing 1, Silent；Ion rifle (standard) 5 4+ 4/5 Piercing Crits 1；(overcharge) 5 4+ 4/5 Hot, Lethal 5+, Piercing 1；Rail rifle 4 4+ 4/4 Devastating 2, Lethal 5+, Piercing 1；Burst cannon (focused) 5 4+ 3/4 Ceaseless, Heavy (Reposition only), Punishing；(sweeping) 4 4+ 3/4 …Torrent 1"；Twin pulse carbine 4 4+ 4/5 Ceaseless；Ram/Gun butt/Fists 3 5+ 2/3。官方无数据集缺的武器档位，反向亦无。

### 能力/动作（双向核对一致）
- 各特工能力与独特动作名单与官方一致；Art of War、Veteran、Drone Controller、Medic!、Group Activation、Fearless on the Frontline、Inertial Dampener、Grenadier Specialist、Analyse、High-intensity Markerlight、Shield Generator、Grav-inhibitor、Drone（5 种变体）、MARKERLIGHT/SIGNAL/SYSTEM JAM/REMOTE PILOT/MEDIKIT/PULSE ACCELERATOR 文本与官方正文一致（子弹点在数据集展平，无实质差异）。

### 计谋/装备
- 4 战略计谋（RECON SWEEP、SUPPRESSING FIRE、BONDED、TAKE COVER）＋4 交火计谋（A WORTHY CAUSE、SUPPORTING FIRE、SAVIOUR PROTOCOLS、POINT-BLANK FUSILLADE）＋4 阵营装备（TARGET ANALYSIS OPTIC、HIGH-INTENSITY MARKERLIGHT、PHOTON GRENADE、ORBITAL SURVEY UPLINK）文本与官方一致；SAVIOUR PROTOCOLS 已含旧勘误句“That friendly DRONE operative is only in cover or obscured if the original target was.”；POINT-BLANK FUSILLADE 已含“…resolve the first attack dice (i.e. defender instead of attacker).”；fluff 一致。

### R1 实质不一致（已覆盖）：MARKERLIGHTS 阵营规则——效果表整表缺失＋拆分产物文本错误
- 数据集 faction_rules[0]（Markerlights）只有前两句，faction_rules[1]（MARKERLIGHT 1AP）含动作效果与后续段＋连排一行的表。
- 官方：MARKERLIGHTS 为一条规则，含 MARKERLIGHT 1AP 动作块＋“Once during each of their activations…”段＋“While only some…”段＋五行效果表（RAW 385-423、486-500；LAYOUT 1392-1413）。
- 数据集 faction_rules[1] 文本另有：`excluding MB3 RECON DRONE`（官方 `excluding MB3 RECON`，RAW 398-399）、`ASSAULT GRENADIER ’s`（多余空格）、软连字符 `MARKER­LIGHT`。
- 处理：覆盖层新增 2 条（faction_rules[0].text.en＝官方全文含表；faction_rules[1].text.en＝修正后的后半段）。表格以“值 | 效果”行呈现，单元格文字逐字。
- 注：拆分为转录站产物；覆盖层无删除操作，两条并存已记于此。

### R2 待定（不覆盖）：官方 PDF 正文与自身历史勘误记录矛盾
1. **Art of War**：现行正文“STRATEGIC GAMBIT if this operative is in the killzone. …”（RAW 49-52、LAYOUT 967-977），数据集同。PREVIOUS ERRATAS（RAW 731-736）称首句改为“**Once per battle** STRATEGIC GAMBIT if this operative is in the killzone.”。正文未含“Once per battle”——正文与勘误记录矛盾（勘误未并入正文，或后续版本回退），无法判定适用版本，标待定。**含义差异（限用次数）**，如裁定按勘误，需替换 faction_rules[0] 对应特工能力文本（数据集位置：operatives[0].abilities[0].text.en）。
2. **PHOTON GRENADE**：现行正文“…subtract 2" from its Move stat.”（RAW 660-663、LAYOUT 1532-1536），数据集同。PREVIOUS ERRATAS（RAW 722-727）称效果改为“…subtract 2” from its Move stat **and it cannot perform the Dash action**.”。同上矛盾，标待定。数据集位置：equipment.faction[2].text.en。
3. **Medic!**：正文“…can immediately perform a free Dash action…”（RAW 108）与勘误记录“…can **then** immediately perform…”（RAW 750）仅差一个 then，纯措辞，无实质差异，不处理。

### 措辞差异（不覆盖，记录）
- Fearless on the Frontline：数据集“（taking precedence over the Markerlight action's normal conditions）”官方“（this takes precedence over …）”（RAW 164-165）。含义同。
- 令牌 tok[9] 名称“Highintensity Markerlight token”缺连字符，官方“High-intensity Markerlight token”（LAYOUT 1416-1419）。覆盖层仅支持 *.text.en 替换，令牌名无法修，记录于此。
- POINT-BLANK FUSILLADE：“activation / counteraction”（数据集）vs “activation/counteraction”（官方 RAW 636）——空格规范化。
- 阵营规则拆分产物条目名“MARKERLIGHT 1AP”（数据集 faction_rules[1].name）非官方规则名（官方规则名 MARKERLIGHTS）。

### ERRATA/RULES COMMENTARY
- ERRATA NOVEMBER '26：MARKERLIGHTS 表第 5 行改“Seek weapon rule if the target is within 8".”——数据集与正文均已体现 ✓。
- PREVIOUS ERRATAS 各条均已并入正文（除 R2 两条待定）。
- 本 PDF 无 RULES COMMENTARY 问答节；数据集 faq=[] 正确。

### 其他
- 12 令牌名与官方 MARKER/TOKEN GUIDE 一致（除上述 tok[9] 连字符）。
- archetypes: Infiltration/Recon ✓；kill team 构成表（11+1、选择限制、pulse weapon 定义）为选军信息，数据集无此节，非比对范围。
