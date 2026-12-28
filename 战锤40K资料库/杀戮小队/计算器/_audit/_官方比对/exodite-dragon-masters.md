# 官方比对：exodite-dragon-masters（Exodite Dragon Masters 艾克索德龙主）

官方档：`kt_data/official/exodite-dragon-masters.txt`（eng_02-12_kt_team_rules_exodite_dragon_masters…，pdf 21 页，last-modified 2026-11-27，含 ERRATA NOVEMBER '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES、DESIGNER'S COMMENTARY）
数据集：`kt_data/teams/exodite-dragon-masters.json`（source=merged，4 特工）

## 一行结论
比对条目数：约 105（4 特工全部武器 12 件/属性/能力 10 条＋5 阵营规则（Drakesteed Agility＋SPRINT/TURN＋Draconic Cavalry Tactics＋Mercurial Speed）＋15 条升级阵营规则＋8 计谋＋4 装备＋15 令牌＋25 问答＋3 条勘误核验）｜数值不一致：0｜名单缺失：0（15 条升级规则在数据集 ploys.strategic_asset 下，内容一致，归类差异见 R1）｜文本滞后：0｜措辞差异：7（其中 5 处文本错误已覆盖）

## 武器面板小计：一致（4/4 特工、12/12 件＋EARTHEN WRATH 升级附面板；多档位：Long rifle mobile/stationary；星号脚注 Aimed*、Earthen Wrath* 均有脚注文本）

## 明细

### 特工属性（4/4 一致）
三名骑手 4/12"/3+/24/⌀75x42mm；Drakolithe 2/8"/5+/7/⌀32mm（官方 RAW 22-29、35-40、52-60、97-103；LAYOUT 数据卡同）。

### 武器面板逐件核对（12 件全一致）
Solar carbine 4 3+ 3/3 Devastating 1；Long rifle (mobile) 4 3+ 3/3 Devastating 1；(stationary) 4 2+ 3/3 Devastating 3, Aimed*；Venomcrest spit 4 3+ 3/4 R8, Severe, Torrent 2"；Drakesteed fangs & talons 6 3+ 3/5 Brutal；Moonblades 5 3+ 4/6 Lethal 5+；Hunting blade 3 3+ 3/5 Lethal 5+；Stone stave 4 3+ 3/5 PSYCHIC, Lethal 5+, Shock, Stun；Fangs & talons 4 3+ 3/4 Rending。升级面板 Earthen Wrath 4 3+ 4/3 WR Devastating 2, Saturate, Earthen Wrath*（RAW 465-467）——注意此面板属 STONESINGER UPGRADE 卡（RAW 459-469），不在任何特工数据卡上；官方有而数据集无的特工武器：无（Drakolithe 数据卡仅 Fangs & talons 一件，脚本误吸附的 Earthen Wrath 行即升级卡面板）。

### R1 归类差异（不覆盖，记录）
- 官方结构：Drakesteed Agility（含 SPRINT 0AP/TURN 1AP 两张续卡）、Mercurial Speed、Draconic Cavalry Tactics 为 FACTION RULE；另 15 张升级卡（CLANBLADE UPGRADE 5 张：FOCUSED REFLECTION、SPEARTIP OF THE CLAN、MOONSONG CULL、SPECTRAL NIMBUS、BLADED STANCE；LEYSTALKER UPGRADE 5 张：ELUSIVE PHANTASM、FATED SHOT、NOMAD EXECUTIONER、NEXUS SENTINEL、GLOAMING MANTLE；STONESINGER UPGRADE 5 张：WAILS OF THE WORLD、WIND'S GRACE、EARTHEN WRATH、CLEANSING OF THE PALE MOON、SOW THE SEEDS）均为 FACTION RULE 卡。
- 数据集：faction_rules[0..4] 收前四条（SPRINT/TURN 拆为两条）；15 条升级在 `ploys.strategic_asset`（site 源分类）。**内容逐字核对 15/15**（除已覆盖 2 条）一致。覆盖层无移动操作，记录。

### 已覆盖（5 条替换）
1-3. 三条 "Xxx Upgrades" 特工能力缺 "(see Faction Rules)" 括注（官方 RAW 19-21、49-51、66-67）→ 替换 operatives[0].abilities[1]、operatives[1].abilities[2]、operatives[2].abilities[0]。
4. NEXUS SENTINEL（ploys.strategic_asset[8]）：数据集 "pointblank shot"（官方 "point-blank shot"，RAW 421-422 连字符跨行）→ 替换。
5. EARTHEN WRATH（ploys.strategic_asset[14]）：数据集表头前冗余武器名＋星号空格 → 按官方逐字替换（含面板行）。
6. LEAP（ploys.firefight[1]）：数据集 "terrain feature s"（官方 "features"，RAW 589）→ 替换；末句含 ERRATA NOVEMBER '26 改文 ✓。
（注：合计 6 条替换条目，涉及上述 6 处。）

### 计谋/装备/令牌
- 4 战略（WIND-SWIFT PRECISION、DRACONIC FURY、SINUOUS FLUX、RIDE THEM DOWN）＋4 交火（SURVIVALIST SPIRIT、LEAP、FERAL HUNGER、RIDING MASTERY）文本与 fluff 一致（DRACONIC FURY/RIDE THEM DOWN 的 bullet 展平、SPEARTIP OF THE CLAN/FATED SHOT 的 bullet 展平，记录）。
- 4 装备（DRAGONSCALE MESH、CLAN TALISMANS、LILEATHAN CRYSTAL MATRICES、SPIRIT STONES）逐字一致。
- 15 令牌（Remaining Actions、Sow the Seeds、Speed (SPEED 3- indicated by no token)、Spectral Nimbus、Wails of the World、Wind's Grace、Song of Renewal、Fated Shot、Nexus Sentinel、Dragonscale Mesh、Clan Talismans、Lileathan Crystal Matrices、Sprint template、Front/Back Pivot Template、Centre Pivot Template）与官方 MARKER/TOKEN GUIDE（RAW 533-560、560-564）双向一致。

### 措辞差异（不覆盖，记录）
1. Mercurial Speed、DRACONIC FURY、RIDE THEM DOWN、SPEARTIP OF THE CLAN、FATED SHOT 的 bullet 点在数据集展平丢失（官方 RAW 187-190、528-531、617-623、269-273、344-349）。
2. SPRINT/TURN 与 Draconic Cavalry Tactics 在官方 PDF 文本流中有 "RULE CONTINUES ON OTHER SIDE" 分隔与卡片跨页穿插（RAW 104-135、171、229），数据集拼接正确、内容逐字一致。
3. CLEANSING OF THE PALE MOON 动作标题在 RAW 文本流折行为 "CLEANSING OF 1AP / THE PALE MOON"（RAW 476-477），数据集按渲染顺序重组为 "CLEANSING OF THE PALE MOON 1AP"，正确。
4. 武器 rules 数组星号 "Aimed *"、"Earthen Wrath *"（官方紧贴 "Aimed*"、"Earthen Wrath*"）——数组不可覆盖。

### ERRATA/RULES COMMENTARY/DESIGNER'S COMMENTARY
- ERRATA NOVEMBER '26：LEAP 末句改文——正文与数据集均已体现 ✓。
- PREVIOUS ERRATAS 2 条（SPRINT/TURN 条件末句加 "An operative cannot perform this action while it has a Conceal order…"）已并入正文且数据集一致 ✓（RAW 119-121、132-135）。
- PREVIOUS RULES COMMENTARIES 25 条问答（RAW 725-881）→ 覆盖层全部 append 至 faq（数据集原为空）。答案前 PDF 项目符号字形 \x07 剔除；Q8/Q9/Q17 答案后的插图标注（"3" MOVE…"、CENTRE/FRONT-BACK PIVOT POINT）不属问答正文，剔除并记录。
- DESIGNER'S COMMENTARY（RAW 1025-1068）：设计者评述散文（无 Q/A 形式），非规则条目，不进 faq，记录备查。
