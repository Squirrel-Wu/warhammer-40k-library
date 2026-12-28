# 官方逐字比对：raveners（蛇虫）

- 比对日：2026-12-28。只读比对。产物＝本记录＋新建 `kt_data/_overrides/raveners.json`（faq×5，含任务点指定问答）。
- 官方存档：`计算器/kt_data/official/raveners.txt`（RAW=行 6-411 区，LAYOUT=行 412 区起）。自带 UPDATE LOG＋RULES COMMENTARY OCTOBER ’26（行 417-423，1 条）＋PREVIOUS ERRATAS（行 424-488，12 条）＋PREVIOUS RULES COMMENTARIES 问答 4 条（行 489-515）。
- 数据集：`计算器/kt_data/teams/raveners.json`（merge_data/1）。
- 方法：同 kasrkin.md。

## 一、比对条目数
特工 6（双向）｜武器面板 15 行全量｜属性 6×4=24 项＋底座 6（PRIME 19 伤⌀40mm、其余 18 伤）｜特工行动 2（TOXIC LUNGE 1AP、DISTEND DORSAL SAC 1AP）＋特工能力 9｜阵营规则 4（Burrow／BURROW 1AP／Tunnel／Predatory Instincts）｜战略 4＋交火 4＋装备 4｜指示物 9（官方 "Tunnel markers" 一组，数据集按 Tunnel marker 0-4 拆 5 条，集合一致）｜文本条目 52。

## 二、武器面板小计（全量）
一致 15／不一致 0／官方有数据集无 0／数据集有官方无 0。勘误落实核验：TREMORSCYTHE "Scything talons & rending claws" 更名+Rending（卡片行 24＝数据集）；FLESHSKEWER 勘误（Piercing Crits 1 增、Prey* 删）已落实。

## 三、实质不一致（覆盖层处理）
无。全部现行/既往勘误均已在数据集：Tunnel 近距句删＋"measured through Wall terrain" 增句（faction_rules[2]）；BURROW 条件 "while carrying a marker, or if it isn’t either underground or on your TUNNEL"（faction_rules[1]）；TOXIC LUNGE；SUBTERRANEAN AMBUSH 首段新文＋"(if possible and relevant)"（operatives[2].abilities[0]）；DISTEND DORSAL SAC；SLITHERING EVASION；WHIPCORD EMERGENCE "re-roll any of your defence dice results of one result"（ploys.strategy[1]）；WRITHE OUT OF SIGHT。

## 四、措辞差异／待定记录
SYNAPTIC LINK：PREVIOUS ERRATAS（行 444-449）"All bullet points changed to read" 引文为 4 选项（含 "• Equal, nothing happens."）；现行卡片（行 64-69）与数据集均为 3 选项（无 Equal 项，Equal 落入 "Any other result, nothing happens"，结算等价）→ PDF 内部差异，记待定。

## 五、问答（→faq，已入覆盖层×5）
1. （RULES COMMENTARY OCT ’26，任务点）敌方特工被移除并重设（VESPID FLY／Tomb World Teleport）时 Tremorscythe 能否以 Subterranean Ambush 打断 → A: No。
2. 打断致敌残废/继续时下一个激活归谁 → A: 均归对手（Tremorscythe 已耗用你的激活）。
3. 地下 Ravener 是否算"在杀戮区内"（Implant 战术行伤句）→ A: Yes（其他战术行伤仍要求在杀戮区内）。
4. 已耗尽 Tremorscythe 能否反制打断（尚有其余就绪队友时）→ A: Yes。
5. 被对手规则禁止射击/格斗该敌时激活/反制是否仍取消 → A: No（视为已满足要求继续）。

## 六、结论
比对条目数 52｜数值不一致 0｜名单缺失 0｜文本滞后 0｜措辞差异 1（SYNAPTIC LINK 选项数，待定）｜问答新增 5
