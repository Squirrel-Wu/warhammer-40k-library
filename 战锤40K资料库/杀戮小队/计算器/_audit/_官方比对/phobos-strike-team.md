# 官方逐字比对：phobos-strike-team（恐惧突袭小队）

- 比对日：2026-12-28。只读比对。产物＝本记录；覆盖层无新增。
- 官方存档：`计算器/kt_data/official/phobos-strike-team.txt`（RAW=行 6-503，LAYOUT=行 504-1518）。自带 UPDATE LOG＋ERRATA OCTOBER ’26（行 508-518，1 条）＋PREVIOUS ERRATAS（行 519-551，4 条），无问答节。
- 数据集：`计算器/kt_data/teams/phobos-strike-team.json`（merge_data/1）。
- 方法：同 kasrkin.md。

## 一、比对条目数
特工 13（双向）｜武器面板 31 行全量｜属性 13×4=52 项＋底座 13（含 HEAVY INTERCESSOR GUNNER 移动 5\"、⌀40mm；SABOTEUR 等）｜特工行动 2（HELIX GAUNTLET 1AP、AUSPEX SCAN 1AP）＋特工能力 18｜阵营规则 4（Omni-Scrambler／Terror／Astartes／Multi-Spectrum Array）｜战略 4＋交火 4＋装备 4｜指示物 10｜文本条目 64。

## 二、武器面板小计（全量）
一致 31／不一致 0／官方有数据集无 0／数据集有官方无 0。属性＋底座全一致；关键词全一致。

## 三、实质不一致（覆盖层处理）
无。十月现行勘误 OMNI-SCRAMBLER 首选项新文（行 512-518）已同时写入卡片（行 269-274）与数据集 faction_rules[0]；PREVIOUS ERRATAS 4 条（DEADLY SHOTS 行 520-524、HELIX ADEPT Medic! "D3 wounds" 行 525-542、GRAV-CHUTE 行 543-547、DETONATE WEAPON 近距规则句行 548-551）均逐字在数据集（ploys.strategy[2]／operatives[2].abilities[0]／operatives[11-12].abilities[0]／operatives[3].abilities[1]）。

## 四、措辞差异／待定记录
1. 数据集多条规则用 "-" 作列表符，官方用 "•"（如 Omni-Scrambler 两选项、Tactical Advantage 三选项）；逐字归一比对时仅差列表符，语义逐字一致 → 格式差异，不处理。
2. 指示物命名风格：数据集 "Omniscrambler Token／Explosives Marker…" vs 官方 "Omni-scrambler token／Explosives marker"（行 323-338）— 名称显示差异，规则无涉。
3. 行动 AP 全一致（AUSPEX SCAN 1AP 等）。

## 五、问答
官方无问答节；faq 保持空。

## 六、结论
比对条目数 64｜数值不一致 0｜名单缺失 0｜文本滞后 0｜措辞差异 0（另有列表符/命名风格格式差异 2 项记录在案）
