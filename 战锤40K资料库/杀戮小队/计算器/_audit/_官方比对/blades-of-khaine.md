# 官方比对：blades-of-khaine（Blades of Khaine 卡因之刃）

官方档：`kt_data/official/blades-of-khaine.txt`（eng_29-04_killl_team_team_rules_blades_of_khaine…，pdf 16 页，last-modified 2026-04-27，含 ERRATA APRIL '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES）
数据集：`kt_data/teams/blades-of-khaine.json`（source=merged，6 特工）

## 一行结论
比对条目数：约 88（6 特工全部武器 24 件/属性/能力 9 条＋1＋15 阵营规则（支派技艺）＋8 计谋＋4 装备＋3 令牌＋3 问答＋6 条历史勘误核验）｜数值不一致：0｜名单缺失：0（15 条支派技艺在数据集 ploys.strategic_asset 下，内容一致，归类差异见 R1）｜文本滞后：0｜措辞差异：3

## 武器面板小计：一致（6/6 特工、24/24 件；多档位：Triskele throw/slice；SHRIEK-THAT-KILLS 支派技艺附武器面板 Shriek-that-kills 5 3+ 1/2 WR Range 6", Saturate, Seek Light, Stun, Torrent 1"，数据集在技艺文本内逐字收录）

## 明细

### 特工属性（6/6 一致）
- 三名 Exarch 3/7"/3+/9/⌀28mm；Dire Avenger Warrior、Howling Banshee Warrior 3/7"/4+/8/⌀28mm；Striking Scorpion Warrior 3/7"/3+/8/⌀28mm——与 ERRATA APRIL '26（Save 改 3+）一致 ✓（官方 RAW 18-23、38-43、54-59、70-75、90-95、105-110、120-125；LAYOUT 815-831、834-846、848-863、866-883、884-898、901-919、922-937）。

### 武器面板逐件核对（24 件全一致）
Shuriken catapult 4 3+ 3/4 Rending；Shuriken pistol 4 3+ 3/4 R8, Rending；Twin shuriken catapult 4 3+ 3/4 Ceaseless, Rending；Diresword 5 3+ 4/5 Lethal 5+, Rending；Fists 4 3+ 2/4；Gun butts 3 4+ 2/3；Power weapon（Exarch）5 3+ 4/6 Lethal 5+／（HB Warrior）4 3+ 4/6；Triskele (throw) 4 3+ 2/3 R8, Rending, Torrent 2"；Executioner 5 3+ 3/7 Lethal 5+；Mirrorswords 5 3+ 4/6 Ceaseless, Lethal 5+；Triskele (slice) 5 3+ 4/5 Rending；Twin shuriken pistols 4 4+ 3/4 R8, Ceaseless, Rending；Biting blade 5 3+ 5/6 Rending；Scorpion's claw and chainsword 5 3+ 4/6 Brutal, Lethal 5+；Twin chainswords 5 3+ 4/5 Ceaseless, Rending；Chainsword 4 3+ 4/5 Rending。RAW（6 表 25 行含 Shriek-that-kills）与 LAYOUT 互校一致；官方有而数据集无的武器：无；反向：无。

### 能力/动作（双向一致）
Defence Tactics、Exarch（三名 Exarch）、Shimmershield、Banshee Mask（×2）、Mandiblasters（×2）——名单与正文均与官方一致（RAW 7-17、31-35、64-67、82-87、100-102、114-117）。

### 阵营规则（R1 归类差异，内容一致）
- 官方结构：ASPECT TECHNIQUES 总则 1 张 FACTION RULE 卡＋15 张 "<Aspect> ASPECT TECHNIQUE" FACTION RULE 卡（RAW 126-148、147-171、214-229、230-246、251-265、266-287、288-300、301-316、317-334、335-351、352-367、368-381、382-396、397-413、432-445、446-461）。
- 数据集：faction_rules[0]=Aspect Techniques 总则（文本一致）；15 条技艺在 `ploys.strategic_asset`（site 源分类；notes 已注明 site 15 条/wahapedia 无此类别）。**内容逐字核对 15/15 一致**（含 RAIN OF TEARS、SHRIEK-THAT-KILLS 面板）。覆盖层无移动操作，归类差异记录于此，不覆盖。

### 计谋/装备/令牌
- 4 战略（FOREWARNED、RUTHLESS POISE、KHAINE'S VENGEANCE、DANCE OF DEATH）＋4 交火（BLADEWIND、STARFALL、FADING LIGHT、CONTEMPT）文本与 fluff 一致；FADING LIGHT 已含勘误句 "before or after it performs an action" ✓。
- 4 装备（RUNE OF PROPHECY、RUNE OF SHIELDING、RUNE OF FORESIGHT、WRAITHBONE TALISMAN）逐字一致。
- 3 令牌（Wraithbone Talisman token、Rune of Shielding token、Rune of Prophecy token）与 MARKER/TOKEN GUIDE（RAW 414-422）一致。

### 措辞差异（不覆盖，记录）
1. 总则与 ACROBATIC 的 bullet 点在数据集展平为 "-"/丢失 "•"（官方 RAW 138-146、279-287）——与各队同款格式差。
2. ACROBATIC 数据集为连排文本（官方分 bullet 三段），内容一致。
3. ASPECT TECHNIQUE 条目名在官方卡上带 "HOWLING BANSHEE ASPECT TECHNIQUE" 类别行，数据集条目名仅技艺名（类别行信息由 category 归类承担）。

### ERRATA/RULES COMMENTARY
- ERRATA APRIL '26：Striking Scorpion Warrior Save 3+ ✓ 数据集已体现。
- PREVIOUS ERRATAS（RAW 585-620）5 条均已并入现行正文且数据集一致（RAIN OF TEARS 文本、SHRIEK-THAT-KILLS Atk 5、ONE WITH THE GLOOM 第二句、STRIKE AND FADE 首句、DEFENCE TACTICS 末句、FADING LIGHT 首句）。
- **正文与勘误史矛盾（以现行正文为准，数据集一致，记录备查）**：PREVIOUS ERRATAS 记 RAIN OF TEARS 改为 "perform a free Dash or Fall Back action…prevents it from performing the Dash or Fall Back action"（RAW 586-594）；现行正文（RAW 259-265）与数据集均为仅 Fall Back（"perform a free Fall Back action up to 3"…prevents it from performing the Fall Back action"）。按红线以现行正文为准，数据集无滞后；同 PDF 内 RULES COMMENTARY 问答亦以 Fall Back 表述，佐证正文为现行。
- PREVIOUS RULES COMMENTARIES 3 条问答 → 覆盖层 append 至 faq（数据集原为空）。
