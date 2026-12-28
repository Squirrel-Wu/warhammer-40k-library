# 官方逐字比对：exaction-squad（强征小队）

- 比对日：2026-12-28。只读比对。产物＝本记录＋`kt_data/_overrides/exaction-squad.json` 追加 5 条（原 2 条逐字未动）。
- 官方存档：`计算器/kt_data/official/exaction-squad.txt`（RAW=行 6-814，LAYOUT=行 815-1552）。自带 UPDATE LOG＋ERRATA OCTOBER ’26（行 526-533）＋PREVIOUS ERRATAS（行 534-591）＋PREVIOUS RULES COMMENTARIES 问答 4 条（行 592-620）。
- 数据集：`计算器/kt_data/teams/exaction-squad.json`（merge_data/1；已含 2 条既有官方覆盖）。
- 方法：同 kasrkin.md（cmp.py／occ.py／abcheck.py＋LAYOUT 武器面板逐卡对照）。

## 一、比对条目数
特工 12（双向）｜武器面板 39 行全量｜属性 12×4=48 项＋底座 12（含 R-VR CYBER-MASTIFF ⌀25mm、SUBDUCTOR 豁免 3+）｜特工行动 8 条＋特工能力 14 条（含既有覆盖 Nuncio-aquila、Medic!）｜阵营规则 3｜战略 4＋交火 4＋装备 4｜指示物 9｜文本条目 70。

## 二、武器面板小计（全量）
一致 39／不一致 0／官方有数据集无 0／数据集有官方无 0。属性＋底座全一致；关键词全一致。十月勘误项全数落实：GUNNER 榴弹发射器 ATK 5／DMG 4/5（卡片行 218＝数据集）；LEASHMASTER 武器表含 Shotpistol 4 4+（勘误"Shotpistol weapon added"，卡片 LAYOUT 与数据集一致）；ATTACK PATTERN "Select two"（卡片行 126＝数据集）；R-VR COMMAND "change one of its attack patterns"（卡片行 83-86＝数据集）。

## 三、实质不一致（覆盖层处理）
1. 官方有、数据集无：ARBITES PROCTOR-EXACTANT 卡片自带 MEDIKIT 1AP 行动（官方行 33-39；数据集该特工只有 Assault Shield／DEPLOY NUNCIO-AQUILA／Nuncio-aquila，两源同缺——站点把 MEDIKIT 误挂在 Chirurgant 名下）。→ 覆盖层追加 `operatives[0].abilities`（unique_action，1AP，text.en＝官方行 34-39 逐字）。
2. 问答 4 条（行 595-620，现行有效）→ 覆盖层追加 faq×4。

## 四、滞后／待定记录
1. VERISCANT（PREVIOUS ERRATAS 行 564-568）：勘误引文在句尾增 "； if the weapon already has that weapon rule, it also has the Lethal 5+ weapon rule."。现行卡片（行 176-182）与数据集、两转录源均无此句 → 以卡片为准，记待定。
2. SPOT（PREVIOUS ERRATAS 行 569-575）：勘误引文增 "within 3\" of this operative"。现行卡片（行 202-208）与数据集均无 → 待定。
3. DEPLOY NUNCIO-AQUILA：数据集 ap_cost=null，官方卡片行 19 作 0AP（覆盖层仅支持 text.en 替换/条目追加，无法改 ap_cost 字段）→ 记录待定。R-VR COMMAND 0AP／VERISCANT 1AP／SPOT 1AP／SIGNAL 1AP／OPTICS 1AP／APPREHEND 0AP／MEDIKIT 1AP 其余 AP 全部一致。
4. 既有 2 条覆盖核验：Medic!（Chirurgant）与官方卡片行 67-73 逐字一致（勘误引文多 "then"，记录同 kasrkin 先例）；Nuncio-aquila 与官方行 7-18 逐字一致。

## 五、问答（→faq，已入覆盖层）
Execution Order 中断后激活是否取消（A: No）；Guilt Reveals Itself 对"不可被选为有效目标"规则是否把 2" 例外放大到 4"（A: Yes）；Handler 同步激活下 Brutal Backup 能否令已格斗者再格斗（A: No）；Marked for Justice 目标被打倒后何时另选（A: 该行动结束时）。

## 六、结论
比对条目数 70｜数值不一致 0｜名单缺失 1（MEDIKIT，已覆盖层补）｜文本滞后 0｜措辞差异 4（VERISCANT/SPOT 勘误引文待定、ap_cost 元数据 1 条、既引 then 1 条）
