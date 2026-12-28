# 官方逐字比对：warpcoven（千子次元密会）

- 比对日：2026-12-28。只读比对。产物＝本记录＋`kt_data/_overrides/warpcoven.json` 追加 3 条（原 2 条逐字未动）。
- 官方存档：`计算器/kt_data/official/warpcoven.txt`（RAW=行 6-574 区，LAYOUT=行 575 区起）。自带 UPDATE LOG＋ERRATA NOVEMBER ’26（行 580-603，3 条现行）＋PREVIOUS ERRATAS（行 604-703）＋PREVIOUS RULES COMMENTARIES 问答 2 条（行 704-717）。
- 数据集：`计算器/kt_data/teams/warpcoven.json`（merge_data/1；已含 2 条既有官方覆盖：Boons of Tzeentch（Echoes 等）、SORCEROUS SCROLLS）。
- 方法：同 kasrkin.md。

## 一、比对条目数
特工 10（双向）｜武器面板 32 行全量｜属性 10×4=40 项＋底座 10（SORCERER 15 伤、RUBRIC MARINE 豁免 2+、TZAANGOR ⌀32mm 等）｜特工行动 6（PROTECTED BY FATE 1AP／RAVAGE DESTINY 1AP／RECONSTITUTION RITUAL 1AP／TEMPORAL FLUX 1AP／ALIGHT 1AP／BRAYHORN 0AP）＋特工能力 11｜阵营规则 2（Boons of Tzeentch 九恩赐／Astartes）｜战略 4＋交火 4＋装备 4｜指示物 0（官方无指示物指南）｜文本条目 69。

## 二、武器面板小计（全量）
一致 32／不一致 0／官方有数据集无 0／数据集有官方无 0。勘误落实核验：DOOMBOLT 4/2、MINDBURN Seek Light、PROSPERINE khopesh ATK 5 且无 Balanced、AUTOPISTOL Range 8"。

## 三、实质不一致（覆盖层处理）
1. ASTARTES（阵营规则第2条）：数据集 text.en（站点源）第二段缺 "WARPCOVEN" 限定（作 "During each friendly HERETIC ASTARTES operative’s activation"），第三段为转述体而非官方原文（"When a friendly WARPCOVEN SORCERER counteracts, it can perform one extra 1AP action for free…"）。官方卡片（行 355-373）含十一月现行增句逐字全文（同 ERRATA NOVEMBER ’26 行 584-590）。→ 覆盖层追加替换条目 `faction_rules[1].text.en`（官方行 355-373 逐字）。
2. 问答 2 条（行 707-717，现行有效）→ 覆盖层追加 faq×2。

## 四、既有覆盖核验／措辞差异／待定
1. 既有覆盖 Echoes from the Warp＝ERRATA NOVEMBER ’26 行 591-597 引文逐字一致 ✓（现行卡片行 284-287 仍是旧文，系卡片滞后；数据集＝现行勘误）。
2. 既有覆盖 SORCEROUS SCROLLS＝卡片文＋十一月勘误（行 598-603 删末句 Note）合成，与现行等效 ✓；PREVIOUS ERRATAS（行 685-692）引文另含 "This takes precedence over the normal Boons of Tzeentch rules."，现行卡片与两转录源均无此句 → 待定（维持既有覆盖文本）。
3. FATE ITSELF IS MY WEAPON：勘误引文（行 625-629）含 "or retained as a success or critical success"；卡片（行 466-475）缺 "or critical success"；数据集＝勘误引文 ✓（卡片滞后，记录）。
4. CAPRICIOUS PLAN：勘误引文（行 641-646）"and/or you can change its order instead"；卡片（行 506-516）与数据集作 "or you can change its order instead" → 待定。
5. PROSPERINE/PROSERPINE：卡片作 "Prosperine khopesh"，勘误条目名作 "PROSERPINE"；数据集＝卡片拼写 → 记录。
6. BOONS 卡片文滞后（Echoes 等，见 1）；BOONS 其余恩赐（Time-Walk/Warp Swell/Mutant Appendage/Immaterial Flight/Twist of Fate/Astral Bombardment/Master of the Immaterium/Incorporeal Sight）卡片＝数据集（既有覆盖文）逐字一致。

## 五、问答（→faq，已入覆盖层×2）
Psychic Cabal 是否连带取得对方 Sorcerer 的恩赐收益（A: No）；Temporal Flux 目标处于禁 PSYCHIC 区能否移除重设（A: No to both）。

## 六、结论
比对条目数 69｜数值不一致 0｜名单缺失 0｜文本滞后 1（ASTARTES，已覆盖层替换）｜措辞差异 5（卡片滞后/勘误引文差异，1 项既有覆盖维持）｜问答新增 2
