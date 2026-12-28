# 官方逐字比对：deathwatch（死亡守望）

- 比对日：2026-12-28。只读比对。产物＝本记录＋`kt_data/_overrides/deathwatch.json` 追加 1 条（原 1 条逐字未动）。
- 官方存档：`计算器/kt_data/official/deathwatch.txt`（RAW=行 6-458 区，LAYOUT=行 459 区起）。自带 UPDATE LOG＋ERRATA NOVEMBER ’26（行 464-481，2 条现行）＋PREVIOUS ERRATAS（行 482-532，9 条）＋PREVIOUS RULES COMMENTARIES 问答 1 条（行 533-541）＋DESIGNER’S COMMENTARY（行 685 起，叙述，无问答）。
- 数据集：`计算器/kt_data/teams/deathwatch.json`（merge_data/1；已含 1 条既有官方覆盖：SUFFER NOT THE ALIEN）。
- 方法：同 kasrkin.md。

## 一、比对条目数
特工 11（双向）｜武器面板 35 行全量（三组双档位在卡片提取中括号档位名位移到行尾——Auxiliary grenade launcher (frag)/(krak)、Heavy plasma incinerator (standard)/(supercharge)、Infernus heavy bolter (focused bolt)/(sweeping bolt)——已人工逐档核对，两源与官方一致）｜属性 11×4=44 项＋底座 11（含 AEGIS 豁免 2+、⌀40mm 三名）｜特工行动 0＋特工能力 13｜阵营规则 2（Veteran Astartes／Special Issue Ammunition）｜战略 4＋交火 4＋装备 4｜指示物 8｜文本条目 66。

## 二、武器面板小计（全量）
一致 35／不一致 0／官方有数据集无 0／数据集有官方无 0。任务点核验：Frag cannon (shell)＝官方行 26 "Frag cannon (shell) 4 3+ 5/7 Piercing 1, Rending"（十一月现行勘误"‘Rending’ weapon rule added"，行 468-470），数据集 dmg 5/7、rules=['Piercing 1','Rending'] 逐字一致 ✓。

## 三、实质不一致（覆盖层处理）
无新增。任务点核验：
1. Suffer Not the Alien：既有官方覆盖文本与 ERRATA NOVEMBER ’26 引文（行 472-481，完整引文）逐字一致 ✓；现行卡片未重印新文（卡片滞后），数据集＝现行勘误。
2. SPECIAL ISSUE AMMUNITION 六选项现行文本逐字核对：卡片（行 233-278 区）＝数据集 faction_rules[1]——Blast 1"（含 Torrent 限制括注）/Devastating 1/Lethal 5+/Piercing Crits 1/Saturate/Severe，及引导句 "Up to…" 全文一致 ✓。
3. 问答 1 条（行 536-541，现行有效）→ 覆盖层追加 faq×1。

## 四、措辞差异／待定记录
1. THE SHIELD THAT SLAYS：PREVIOUS ERRATAS（行 507-511）引文作 "Normal and Critical Dmg of 4 or more"；现行卡片（行 301-308 区）与数据集作 "Normal Dmg of 4 or more"（无 and Critical）→ PDF 内部差异，待定。
2. SPECIAL ISSUE AMMUNITION：PREVIOUS ERRATAS（行 494-497）"Fourth and fifth bullet points changed to read: '• Piercing Crits 1 / • Rending'"；现行卡片与数据集（两转录源）第 4/5 选项为 Piercing Crits 1／Saturate → PDF 内部差异，待定。
3. VETERAN ASTARTES 两处勘误句（行 483-493）在数据集 faction_rules[0] 逐字一致 ✓；MISSION TACTICS／THE LONG VIGIL／AGGRESSIVE FORCE（含 "This isn’t cumulative with the Shield that Slays strategy ploy."）／AUSPEX TRIANGULATION 追加句／ADVANCED OMNI-SCRAMBLER 首选项（"equal to the result of the D6"）均在数据集 ✓。

## 五、问答（→faq，已入覆盖层×1）
NEMESIS CLAW FEARMONGER 的 Poison Objective 使敌获得 Terrorchem token 后，能否在受伤结算前用 Sanctus-V Bioscryer Cuffs 移除该指示物 → A: No。

## 六、结论
比对条目数 66｜数值不一致 0｜名单缺失 0｜文本滞后 0（既有覆盖经核与现行勘误逐字一致）｜措辞差异 2（均待定）｜问答新增 1
