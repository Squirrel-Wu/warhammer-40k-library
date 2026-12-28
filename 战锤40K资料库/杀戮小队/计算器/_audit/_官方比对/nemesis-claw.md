# 官方逐字比对：nemesis-claw（恐惧突袭小队·午夜之爪）

- 比对日：2026-12-28。只读比对。产物＝本记录＋`kt_data/_overrides/nemesis-claw.json` 追加 4 条（原 1 条逐字未动）。
- 官方存档：`计算器/kt_data/official/nemesis-claw.txt`（RAW=行 6-419 区，LAYOUT=行 420 区起）。自带 UPDATE LOG＋ERRATA OCTOBER ’26（行 425-433，1 条现行）＋RULES COMMENTARY OCTOBER ’26 问答 1 条（行 434-441）＋PREVIOUS ERRATAS（行 442-507，11 条）。
- 数据集：`计算器/kt_data/teams/nemesis-claw.json`（merge_data/1；已含 1 条既有覆盖 PREMONITION）。
- 方法：同 kasrkin.md。

## 一、比对条目数
特工 8（双向）｜武器面板 32 行全量｜属性 8×4=32 项＋底座 8（全员 ⌀32mm，VISIONARY 15 伤）｜特工行动 3（PREMONITION 1AP／POISON OBJECTIVE 1AP／DISCONCERTING MIMICRY 1AP）＋特工能力 7｜阵营规则 2（Astartes／In Midnight Clad）｜战略 4＋交火 4＋装备 4｜指示物 8（含 Prescience points (Values 1 & 2)）｜文本条目 61。

## 二、武器面板小计（全量）
一致 32／不一致 0／官方有数据集无 0／数据集有官方无 0。勘误落实核验：Terrorchem vial/tainted blade *TERRORCHEM 新文（"including as a result of the Devastating weapon rule"）卡片＝数据集。

## 三、实质不一致（覆盖层处理）
1. 官方有、数据集无：Night Lord Visionary 的 Prescience 规则整条（官方行 7-14；含 Foreboding/Portent 两子项与 "At the end of each turning point, discard your Prescience points." 勘误句；两转录源同缺，站点仅存 PREMONITION 行动与孤立的 Prescience points 指示物）→ 覆盖层追加 `operatives[0].abilities`（ability，text.en＝官方行 7-14 逐字，含 • 列表）。
2. 官方有、数据集无：Night Lord Fearmonger 的 Terrorchem Poison 独立规则（官方行 69-70；Wahapedia 把它并入 POISON OBJECTIVE 文本头部，官方为独立条目）→ 覆盖层追加 `operatives[1].abilities`（ability，text.en＝官方行 69-70 逐字，与现行勘误 TERRORCHEM POISON 改定文一致）。
3. DEATH TO THE FALSE EMPEROR：官方卡片作 "…if that enemy operative also has the ADEPTUS ASTARTES keyword…"（行 302-303）；数据集两源一致作 "the IMPERIUM ADEPTUS ASTARTES keyword"（无此合成关键字，两源同错）→ 覆盖层追加替换条目 `ploys.firefight[1].text.en`（官方行 297-309 逐字）。
4. 问答 1 条（行 437-441，现行）→ 覆盖层追加 faq×1。

## 四、措辞差异／待定记录
1. POISON OBJECTIVE：数据集 ap_cost=null，官方卡片行 24 作 1AP（覆盖层无法改 ap_cost 字段）→ 记录待定。PREMONITION 1AP／DISCONCERTING MIMICRY 1AP 一致。
2. THE BLACK HUNT：十月现行勘误引文（行 430-433）"…an enemy operative that was wounded at the start of the action…"；卡片（行 254-261）作 "who was wounded"；数据集＝勘误引文（"that was wounded"）→ 语义相同，记录。
3. IN MIDNIGHT CLAD 两选项、CHAIN SNARE 末句、COMMS JAMMERS "within 3""、RETURN TO DARKNESS 末句、PREYSIGHT 全文、VOX SCREAM 全文（含递增 CP）勘误文均同时落实在卡片与数据集 ✓。

## 五、问答（→faq，已入覆盖层×1）
VENTRILOKAR 的 Disconcerting Mimicry 迫使敌方冲刺时能否套用对手规则（如 VESPID FLY）→ A: No。

## 六、结论
比对条目数 61｜数值不一致 0｜名单缺失 2（Prescience、Terrorchem Poison，均已覆盖层补）＋文本替换 1（DEATH TO THE FALSE EMPEROR，两源同错）｜文本滞后 0｜措辞差异 3（含 ap_cost 元数据 1 条）｜问答新增 1
