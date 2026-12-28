# 官方比对：battleclade（Battleclade 圣械廷战斗队）

官方档：`kt_data/official/battleclade.txt`（eng_battleclade_online_rules…，pdf 16 页，last-modified 2026-08-19，含 ERRATA AUGUST '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES、DESIGNER'S COMMENTARY）
数据集：`kt_data/teams/battleclade.json`（source=merged，7 特工）

## 一行结论
比对条目数：约 55（7 特工全量＋1 阵营规则＋8 计谋＋4 装备＋6 令牌＋6 问答）｜数值不一致：0｜名单缺失：0｜文本滞后：0（2 条待定）｜措辞差异：1（问答缺失 6 条已覆盖）

## 武器面板小计：一致（7/7 特工；多档位：Lascutter close/short、Heavy bolter focused/sweeping；Eradication pistol 的 “1\" Devastating 3” 规则名逐字一致）

## 明细

### 特工属性（7/7 一致）
Technoarcheologist 3/6"/3+/9/⌀32mm；Servitor Underseer 3/6"/3+/9/⌀32mm；Auto-Proxy/Breacher/Combat/Technomedic 2/5"/4+/8/⌀25mm；Gun Servitor 2/5"/4+/11/⌀32mm（RAW 27-33, 40-45, 69-74, 90-95, 108-113, 126-131, 140-145）。

### 武器面板逐件核对
- 全一致：Eradication pistol 4 3+ 4/2 Range 8", 1" Devastating 3, Lethal 5+；Servo-arc claw 4 3+ 3/4 Severe, Shock（含 AUG '26 勘误 Hit 改 3+，数据集已是 3+）；Taser goad 4 4+ 3/4 Lethal 5+, Shock；Lascutter (close) 4 3+ 4/5 R2 L5+ Piercing 2；(short) 4 3+ 4/5 R6 L5+；Hydraulic pincer & lascutter 4 4+ 4/6 L5+；Incendine igniter 4 2+ 4/4 R6 Saturate Torrent 1"；Meltagun 4 4+ 6/3；Phosphor blaster 4 4+ 3/4 Blast 1", Severe（含勘误补入 Blast 1"）；Servo-claw 3 4+ 3/4；Heavy arc rifle 5 4+ 4/6 Heavy (Dash only), Piercing 1, Stun；Heavy bolter (focused) 5 4+ 4/5；(sweeping) 4 4+ 4/5 + Torrent 1"；Augmetic claw 3 4+ 4/5 Brutal；Master-crafted radium pistol 4 3+ 2/4 Balanced, Rending；Dataspikes 3 5+ 2/3；Servo-chirurgic claw 4 4+ 3/4 Rending。

### 能力/动作（双向一致）
Seeker of Divine Arcana、OMNISCANNER、Achillan Eye、GAZE OF THE OMNISSIAH、BREACH、DATACORONAL ACCUMULATOR（含勘误改名后条目）、NETWORK OVERRIDE（含 AUG '26 “must select a different friendly operative each time”）、Mechanosuture Array、EXPEDIENT REPAIR 文本逐字一致（子弹点展平）。

### 计谋/装备
- 4 战略（NOOSPHERIC POSSESSION、DUTY OF RECLAMATION、INCANTATION OF THE IRON SOUL、PRIORITISED ACQUISITION）＋4 交火（SYSTEM EXORCISM、REMOTE ACCESS、AUTO-FERRIC SUPPLICATION、SERVILE SURROGACY）正文逐字一致、fluff 一致。
- 4 装备：COVERT GUISES、ELECTROMANTIC CAPACITORS（已含勘误删除“ready”后文本）、CONCEALED APPARATUS 逐字一致。

### 问答（已覆盖）：PREVIOUS RULES COMMENTARIES 6 条未入数据集
- 数据集 faq=[]；官方 RAW 535-567 有 6 条问答（Noospheric Network 反击后不可 on guard；Remote Access 不可 4\" 放标记；System Exorcism 移除全部同类指示物；区域型规则不受 System Exorcism 影响；对手无可激活特工仍可 NETWORK COUNTERACT；System Exorcism 可打断激活取消/中断规则）。
- 处理：覆盖层新增 6 条 append 至 faq（各含 q/a en）。
- DESIGNER'S COMMENTARY（RAW 706 起）为设计者评述散文，非问答/规则条款，不入 faq，记于此。

### 待定 R1（不覆盖）：SYSTEM EXORCISM 末句——正文与勘误记录矛盾
- 正文（RAW 363-365）：“This ploy cannot allow it to regain lost wounds, ignore the effects of being injured or remove mission pack rules.”数据集同。
- PREVIOUS ERRATAS（RAW 477-482）：末句改为“…or remove mission pack rules **or remove -1APL that you've applied to it (i.e. from TRANSFER POWER**.”（该记录本身缺收尾括号/句号）。正文未含“remove -1APL that you've applied to it”限制。与 pathfinders 同类的正文/勘误矛盾，标待定。数据集位置：ploys.firefight[0].text.en。

### 待定 R2（不覆盖）：NEUROCYCLIC RESERVE CELLS——正文与勘误记录矛盾
- 正文（RAW 433-440）：“Once per turning point, whenever you TRANSFER POWER, you can use this rule. If you do, you can TRANSFER POWER for 0AP (this takes precedence over the normal Noospheric Network rules).”数据集同（仅缺正文逗号：“Once per turning point whenever”）。
- PREVIOUS ERRATAS（RAW 527-534）：改为“…you can TRANSFER POWER for 0AP, **but it cannot perform Shoot or Fight actions during that activation** (this takes precedence…).”，且该勘误引文以“After revealing this equipment option, roll one D3.”开头（疑为 COVERT GUISES RAW 419 首句的复制粘贴残留）。正文未含 Shoot/Fight 限制。含义差异，标待定。数据集位置：equipment.faction[3].text.en。

### 措辞差异（不覆盖）
- REMOTE ACCESS：数据集“hatchway ’s”（空格痕迹）vs 官方“hatchway's”（RAW 315-316）；空白归一后同。
- NEUROCYCLIC RESERVE CELLS：数据集缺“Once per turning point”后的逗号（RAW 436）。
- 令牌 6 枚与官方 MARKER/TOKEN GUIDE（RAW 265-276）双向一致。

### ERRATA AUGUST '26
- 两条（Servo-arc claw Hit 3+；NETWORK OVERRIDE 两次使用条件）均已并入正文且数据集一致 ✓。
