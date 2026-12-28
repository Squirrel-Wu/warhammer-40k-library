# 官方比对：chaos-cult（Chaos Cult 混沌教派）

官方档：`kt_data/official/chaos-cult.txt`（eng_02-12_kt_team_rules_chaos_cult…，pdf 14 页，last-modified 2026-11-26，含 ERRATA NOVEMBER '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES）
数据集：`kt_data/teams/chaos-cult.json`（source=merged，7 特工）

## 一行结论
比对条目数：约 45（7 特工全部武器/属性/能力＋2 阵营规则＋8 计谋＋4 装备＋1 问答）｜数值不一致：0｜名单缺失：0｜文本滞后：0（1 条待定）｜措辞差异：1

## 武器面板小计：一致（7/7 特工；多档位：Diabolical stave ranged/melee；Mindwitch Infernal gaze 的 PSYCHIC/Range 6"/Devastating 2/Lethal 3+ 拆分与官方一致）

## 明细

### 特工属性（7/7 一致）
全部 2APL/6"移动/5+豁免；Demagogue 8/⌀32mm、Blessed Blade 8/⌀28mm（勘误改 28，数据集已是 28 ✓）、Iconarch 8/⌀32mm、Mindwitch 8/⌀32mm、Devotee 7/⌀25mm、Mutant 7/⌀25mm、Torment 13/⌀40mm（官方 RAW 20-26、41-46、64-71、80-86、99-104、118-124、146-152、163-169）。

### 武器面板逐件核对
- Demagogue：Diabolical stave (ranged) 4 4+ 3/6 R2" Stun；Pistol 4 4+ 2/3 R8；Diabolical stave (melee) 4 4+ 3/6 Shock, Stun ✓（RAW 48-50）。
- Blessed Blade：Commune blade 4 4+ 4/6 Lethal 5+ ✓（RAW 8）。
- Iconarch：Burning censer 4 2+ 4/4 R5" Saturate, Torrent 2"；Pistol 4 4+ 2/3 R8；Crude melee weapon 3 4+ 2/3 ✓（RAW 73-75）。
- Mindwitch：Infernal gaze 5 3+ 0/0 PSYCHIC, Range 6", Devastating 2, Lethal 3+；Fists 3 5+ 1/2 ✓（RAW 126-127）。
- Devotee：Pistol 4 4+ 2/3 R8；Crude melee weapon 4 4+ 2/3 ✓（RAW 89-90；与 Iconarch 的 3 攻版区分正确）。
- Mutant：Blasphemous appendages 4 4+ 3/4 Ceaseless, Rending ✓（RAW 154）。
- Torment：Hideous mutations 5 4+ 4/5 Ceaseless, Rending ✓（RAW 106）。
- 官方无数据集缺的武器/档位，反向亦无。

### 能力/动作（双向一致）
INCITE SLAUGHTER 1AP、INCITE URGENCY 1AP、Cut Them Down、Attuned In Purpose、Icon Bearer、RUINOUS ICON 1AP（Invigoration/Deterioration 两选项展平、均在）、HEINOUS DELUGE 1AP、MALEFIC VORTEX 1AP、Group Activation、Accursed Mutant、Unnatural Regeneration（Mutant/Torment 两份）、Accursed Torment、Brute 文本均与官方逐字一致（RAW 9-18、27-40、51-63、76-78、91-96、107-116、128-144、155-161）。

### 阵营规则（双向一致）
- ACCURSED GIFTS：导语＋3 段＋6 份礼物卡（Deformed Wings、Fleet、Chitinous、Horned、Sinewed、Barbed）全部展开在 faction_rules[0]，文本逐字一致（RAW 204-268；Barbed 两个子弹点展平）。
- MUTATION：两段＋全部子弹点（TP1=2/TP2=2/TP3=3/TP4+=4、DEVOTEE 击杀可 MUTATE、每回合一次、三选项、上限 5 MUTANT/3 TORMENT、转换三规则）逐字一致（RAW 294-339）。

### 计谋/装备（双向一致）
- 4 战略（EXALTATION IN PAIN、FERVENT ONSLAUGHT、CREATURES OF NIGHTMARE、SICKENING AURA）＋4 交火（FAITHFUL FOLLOWER、ABHORRENT MUTATION、FRENZIED DEMISE、UNLEASH THE DAEMON）＋4 装备（BALEFUL SCRIPT、COVERT GUISES、UNHOLY TALISMAN、VILE BLESSING）名单双向一致、正文与 fluff 逐字一致（RAW 275-290、343-377、383-400、407-423、429-446、455-473）。

### R2 待定（不覆盖）：正文与勘误记录矛盾
- **EXALTATION IN PAIN**：PREVIOUS ERRATAS（RAW 519-523）称首句改为“You can ignore any changes to the Hit stat of friendly CHAOS CULT operatives’ weapons from being injured **(including their weapons’ stats).**”，现行正文（RAW 275-277）与数据集均无“(including their weapons’ stats)”括注——矛盾，标待定。**含义差异（是否连武器全属性修正一并忽略）**，如裁定按勘误，需在 strategy[0].text.en 首句补括注。

### ERRATA 核对
- ERRATA NOVEMBER '26 两条均已并入正文与数据集：SICKENING AURA“…MUTANT or CHAOS CULT TORMENT operatives…”（RAW 482-486 vs 正文 RAW 396-398）✓；MALEFIC VORTEX 第四五句改为“Inflict 1 damage…In addition, in the Ready step of each Strategy phase…”（RAW 487-492 vs 正文 RAW 140-142）✓。
- PREVIOUS ERRATAS 其余各条（BLESSED BLADE base 28、ACCURSED MUTANT、ACCURSED TORMENT、BARBED、MUTATION TORMENT 上限、DEFORMED WINGS、FAITHFUL FOLLOWER、FRENZIED DEMISE、UNLEASH THE DAEMON）均已并入 ✓。

### 问答（已覆盖 1 条）
- PREVIOUS RULES COMMENTARIES 1 条：MUTATE 无处放置新模型时的处理（先移动友军，仍无空间则该特工不可被选为变异对象）→ 覆盖层 append ×1。

### 措辞差异（不覆盖，记录）
1. 令牌：本 PDF 无 MARKER/TOKEN GUIDE 节（grep 验证），数据集 tokens=[] 正确；MALEFIC VORTEX 所需 marker 仅在动作文中提及。

### 其他
- archetypes: Seek & Destroy/Infiltration ✓（RAW 194）；选军表（RAW 196-200、634-638）、特工简介与引语（RAW 553-651）非比对范围。
