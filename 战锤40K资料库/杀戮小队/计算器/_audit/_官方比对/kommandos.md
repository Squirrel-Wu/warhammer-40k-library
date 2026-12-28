# 官方比对：kommandos（Kommandos 特种兵）

官方档：`kt_data/official/kommandos.txt`（eng_17-06_kill_team_team_rules_kommandos…，pdf 13 页，last-modified 2026-06-10，含 RULES COMMENTARY JUNE '26 与 PREVIOUS ERRATAS；无 NOVEMBER '26 勘误节，UPDATE LOG 无条目）
数据集：`kt_data/teams/kommandos.json`（source=merged，11 特工）

## 一行结论
比对条目数：约 108（11 特工全部武器 27 件/属性/能力 20 条＋1 阵营规则＋8 计谋（含 fluff）＋4 装备＋6 令牌＋1 问答＋9 条历史勘误核验）｜数值不一致：0｜名单缺失：0（双向）｜文本滞后：0｜措辞差异：6（其中 4 处转录伪迹已覆盖，其余记录）

## 武器面板小计：一致（11/11 特工、27/27 件；多档位：Burna standard/deluge、Dakka shoota short/long、Rokkit launcha aimed/mobile、Scoped big shoota concealed/stationary/sweeping；星号脚注 Explosive*、Torrent 0"*、Concealed Position* 均有对应脚注文本）

## 明细

### 特工属性（11/11 一致）
- Boss Nob 3/6"/5+/14/⌀32mm；Bomb Squig、Grot 2/6"/5+/5/⌀25mm；其余 8 人 2/6"/5+/10/⌀32mm（官方 RAW 20-25、37-42、54-59、74-77、81-85、104-109、126-128、145-149、158-161、173-176、197-201、212-215；LAYOUT 604-622、625-641、644-676、677-695、698-714、717-738、741-758、759-783、786-797、800-814、817-832）。

### 武器面板逐件核对（27 件全一致）
Slugga 4 4+ 3/4 R8；Choppa 4 3+ 4/5；Big choppa 5 3+ 5/6；Power klaw 4 3+ 5/7 Brutal, Shock；Explosives 6 4+ 4/5 Blast 1", Limited 1, Explosive*；Bite 3 4+ 4/5；Burna (standard) 4 2+ 3/3 R8, Saturate, Torrent 2"；Burna (deluge) 4 2+ 3/3 R4, Saturate, Seek, Torrent 0"*；Fists 3 3+ 3/4；Dakka shoota (short range) 5 4+ 3/4 R9, Ceaseless；(long range) 5 4+ 3/4；Shokka pistol 6 4+ 1/0 R8, Devastating 2, Severe, Stun；Breacha ram 4 4+ 5/5 Brutal, Severe, Shock；Rokkit launcha (aimed) 6 4+ 4/5 Blast 1", Ceaseless, Heavy (Dash only)；(mobile) 6 4+ 4/5 Blast 1"；Scoped big shoota (concealed) 5 3+ 3/3 Devastating 2, Heavy, Silent, Concealed Position*；(stationary) 5 3+ 3/3 Devastating 2, Heavy；(sweeping) 5 3+ 3/4 Heavy (Dash only), Torrent 1"；Grot choppa 3 5+ 1/4；Throwing knives 4 3+ 2/5 R6, Silent；Twin choppas 4 3+ 4/5 Ceaseless, Lethal 5+。官方有而数据集无的武器/档位：无；反向：无。RAW 与 LAYOUT 两段武器表互校一致。

### 能力/动作（双向一致）
Krumpin' Time、GET IT DUN!（文本断词已覆盖，见下）、*Explosive 脚注、Boom!、Stoopid、Expendable、Taktical Wot-notz、BREACH、*Torrent 0" 脚注（数据集收为 kind=note 匿名条目，正文逐字一致）、I Got a Plan Ladz、LISTEN IN、DAKKA DASH、Sneaky Zogger、GRAPPLING HOOK、Dat All You Got?、*Concealed Position 脚注——名单双向一致，正文一致（除已列差异）。

### 计谋/装备/令牌
- 4 战略（DAKKA! DAKKA! DAKKA!、WAAAGH!、SKULK ABOUT、SSSSHHHH!）＋4 交火（JUST A SCRATCH、KRUMP 'EM!、KUNNIN' BUT BRUTAL、SHAKE IT OFF）文本与 fluff 逐字一致。
- 4 装备：CHOPPAS/DYNAMITE/HARPOON 数据集表格连排带冗余武器名（已覆盖）；COLLAPSIBLE STOCKS 正文一致（bullet 点展平，含义无差）。
- 6 令牌（Explosives token、Dynamite token、Stun Grenade token、Breach marker、Harpoon token、Smoke Grenade token）与官方 MARKER/TOKEN GUIDE（RAW 216-220）双向一致。

### 差异明细（官方｜数据集）
1. **已覆盖** GET IT DUN!（RAW 51｜LAYOUT 618）：官方 "…or while counteracting."，数据集 "…or while counteract ing."（断词）→ 覆盖层替换 operatives[0].abilities[0].text.en。
2. **已覆盖** CHOPPAS/DYNAMITE/HARPOON（RAW 323-324/369-373/383-386）：官方表格 "NAME ATK HIT DMG"＋行；数据集表头前多一个武器名（"…better version. Choppa NAME ATK HIT DMG…" 等）→ 覆盖层逐字替换三条 equipment.faction[N].text.en。面板数值两边一致。
3. 记录：Expendable 数据集 "kill/ elimination op"（斜杠后多空格）、"' escape '"（引号内侧多空格）（官方 RAW 65-71）；GRAPPLING HOOK 官方 PDF 文本流 "operative.Remove"（句间丢空格，RAW 186、LAYOUT 767），数据集补了空格——以 PDF 排版看数据集正确，不覆盖；Taktical Wot-notz、COLLAPSIBLE STOCKS 的 bullet 点在数据集展平丢失（官方 RAW 31-32、356-358）——与已完成各队同款格式差，无实质影响；武器 rules 数组里星号写法 "Explosive *"/"Torrent 0" *"/"Concealed Position*"（官方脚注星号紧贴 "Explosive*"、'Torrent 0"*'）——rules 数组不可覆盖，记录。

### ERRATA/RULES COMMENTARY
- RULES COMMENTARY JUNE '26：1 条问答（Bomb Squig Boom! 经门/舱门互殴时对方是否为次要目标——No.）→ 覆盖层 append 至 faq（数据集原为空）。
- PREVIOUS ERRATAS（RAW 400-436）9 条全部已并入现行正文且数据集一致：Big choppa Atk 5（删 Punishing）、Power klaw 加 Shock、Krumpin' Time 新增、Dakka shoota short Range 9"（原 6"）、COLLAPSIBLE STOCKS 首句改写＋删 Dakka shoota bullet、Sneaky Zogger 第二句改写、Expendable 第二句改写、Burna (deluge) Seek Light→Seek＋Torrent 0"*＋脚注。无滞后。

### 其他
- 选军构成（1 Boss Nob 两选一武器＋9 名单、BOY 外每人一份、半选规则）为选军信息，数据集无此节，非比对范围。
- 阵营规则 1 条 THROAT SLITTAS 一致；特工关键词与官方关键字行一致。
