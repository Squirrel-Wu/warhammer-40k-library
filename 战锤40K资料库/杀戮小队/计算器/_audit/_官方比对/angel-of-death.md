# 官方逐字比对：angel-of-death（天使之死）

- 比对日：2026-12-28。只读比对。产物＝本记录；覆盖层无新增。
- 官方存档：`计算器/kt_data/official/angel-of-death.txt`（RAW=行 6-473 区，LAYOUT=行 474 区起）。自带 UPDATE LOG＋ERRATA AUGUST ’26（行 479-488，1 条现行：CHAPTER TACTICS·Hardy 回退既往改动）＋PREVIOUS ERRATAS（行 489-560 区，10 条），无问答节。
- 数据集：`计算器/kt_data/teams/angel-of-death.json`（merge_data/1）。
- 方法：同 kasrkin.md。

## 一、比对条目数
特工 9（双向）｜武器面板 45 行全量｜属性 9×4=36 项＋底座 9（含 HEAVY INTERCESSOR GUNNER 移动 5\"/⌀40mm、ELIMINATOR ⌀40mm）｜特工行动 1（OPTICS 1AP）＋特工能力 8｜阵营规则 2（Chapter Tactics 八选项／Astartes）｜战略 4（含 COMBAT DOCTRINE 三学说）＋交火 4＋装备 4｜指示物 0（官方无指示物指南）｜文本条目 66（另 2 条规则文本短串误报，实为区间阻断，卡片行 131-143/164-175 逐字存在）。

## 二、武器面板小计（全量）
一致 45／不一致 0／官方有数据集无 0／数据集有官方无 0。勘误落实核验：HEAVY INTERCESSOR GUNNER 移动 5"＋Bolt pistol 增配（卡片＝数据集）；Blade 类 Dmg/规则与既往勘误一致。

## 三、实质不一致（覆盖层处理）
无。八月现行勘误（Hardy 回退为 "Whenever an operative is shooting this operative, defence dice results of 5+ are critical successes."）卡片行 331-333＝数据集 faction_rules[0]；HEROIC LEADER 三选项全文（行 47-53）＝数据集 operatives[0].abilities[0]；DOCTRINE WARFARE 两版本（Assault/Devastator＋Tactical）卡片＝数据集。

## 四、措辞差异／待定记录
1. 关键词笔误：官方卡片行 35/797 作 "APEPTUS ASTARTES"（同一张 INTERCESSOR SERGEANT 卡两处），官方其余卡与数据集均作 ADEPTUS ASTARTES → 官方排印笔误，数据集保留 ADEPTUS，记录不覆盖。
2. DOCTRINE WARFARE：勘误引文（行 528 区）作 "When you would use the Combat Doctrine strategy ploy…"；卡片（行 64-70 等）与数据集作 "Whenever you would use…" → 语义相同，数据集＝卡片，记录。
3. Chapter Tactics 其余七选项（Aggressive/Dueller/Resolute/Stealthy/Mobile/Hardy/Sharpshooter/Siege Specialist）勘误文全部落实在卡片与数据集。

## 五、问答
官方无问答节；faq 保持空。

## 六、结论
比对条目数 66｜数值不一致 0｜名单缺失 0｜文本滞后 0｜措辞差异 2（含关键词笔误 1，待定）
