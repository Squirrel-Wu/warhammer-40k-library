# 官方比对：sanctifiers（Sanctifiers 圣化修女）

官方档：`kt_data/official/sanctifiers.txt`（eng_25-02_kt_teamrules_sanctifiers…，pdf 12 页，last-modified 2026-02-18，含 ERRATA FEBRUARY '26、PREVIOUS ERRATAS、PREVIOUS RULES COMMENTARIES）
数据集：`kt_data/teams/sanctifiers.json`（source=merged，11 特工；覆盖层已有 3 条追加，本次只追加不动）

## 一行结论
比对条目数：约 82（11 特工全部武器 22 行/属性/能力 22 条＋2 阵营规则＋8 计谋＋4 装备＋12 令牌＋3 问答＋13 条勘误核验）｜数值不一致：0｜名单缺失：1（Salvationist 的 Conversion Field，官方有而数据集两源均缺，已追加）｜文本滞后：0｜措辞差异：5

## 武器面板小计：一致（11/11 特工、22/22 行；多档位：Twin hand flamers focused/twin torrent、Plasma gun standard/supercharge、Missionary 的 Brazier of holy fire 远近双档（R4 Saturate, Torrent 1", Blaze* 与近战 Shock, Blaze*，数据集两档俱在）；星号脚注 Blaze* 均有脚注文本；Wreathed 官方脚注为上标数字 ¹（RAW 206、178-183），数据集用 “Wreathed*”＋匿名 note 条目收录脚注全文——脚注记号风格差异，记录）

## 明细

### 特工属性（11/11 一致）
Confessor 2/6"/5+/10/⌀32mm；Cherub 2/7"/5+/5/⌀25mm；Death Cult Assassin 3/6"/5+/8/⌀25mm；Miraculist 2/6"/4+/7/⌀25mm；其余 2/6"/5+/7/⌀25mm（官方 RAW 7-12、40-45、96-103、118-125、142-149、164-171、172-177、192-197、227-234、251-258、284-291）。

### 武器面板逐件核对（22 行全一致）
Mace of Censure 4 3+ 5/5 Brutal, Shock；Incentiviser 3 5+ 1/3 Shock；Throwing knives 4 3+ 2/5 R6, Silent；Ritual blades 4 2+ 4/6；Hand flamer 4 3+ 3/3（Persecutor）与 4 2+ 3/3（Preacher/Reliquiant/…）R6, Saturate, Torrent 1", Blaze*；Eviscerator 4 4+ 5/6 Brutal；Twin hand flamers (focused) 4 2+ 3/3 R6, Saturate, Torrent 2", Blaze*；(twin torrent) 4 2+ 3/3 R6, Saturate, Torrent 0", Twin Torrent¹, Blaze*＋脚注；Great hammer 4 4+ 4/4 Brutal, Shock；Holy light 4 2+ 4/3 R8, Devastating 3, Limited 1, Piercing 1, Saturate, Blaze*；Wreathe in fire 4 2+ 4/4 Blast 1", Limited 1, Wreathed¹, Blaze*；Burning hands 1 2+ 7/8 Brutal, Limited 1, Blaze*；Fists 2 5+ 1/2；Brazier of holy fire（远）4 2+ 4/4 R4, Saturate, Torrent 1", Blaze*／（近）4 4+ 4/4 Shock, Blaze*；Meltagun 4 4+ 6/3 R6, Devastating 4, Piercing 2；Ministorum flamer 4 2+ 4/4 R8, Saturate, Torrent 2", Blaze*；Plasma gun (standard) 4 4+ 4/6 Piercing 1；(supercharge) 4 4+ 5/6 Hot, Lethal 5+, Piercing 1；Chainsword 4 4+ 4/5；Gun butt 3 4+ 2/3；Soulstave 3 5+ 2/3；Gun butts 4 4+ 2/3。官方有而数据集无：无；反向：无（本 PDF RAW 无 “NAME ATK HIT DMG WR” 表头行，核对以 LAYOUT 卡面为准）。

### 名单缺失（已追加）：Conversion Field
- SALVATIONIST 卡面（RAW 273-278）有 Conversion Field 能力；数据集 operatives[10]（name.en=Sanctifier Salvationist）仅有 MEDIKIT，两源均缺 → 覆盖层 append（现行正文即一句；PREVIOUS ERRATAS RAW 627-633 记已删除 Piercing 减损段，正文与新增条目均不含 ✓）。
- 原有 3 条覆盖条目（Cherub、TRAINED ASSASSIN、MEDIKIT，均来自 Wahapedia 单边）逐字未动；其中 Cherub/TRAINED ASSASSIN/MEDIKIT 三条的官方卡面原文与官方现有文本核对一致（Cherub bullet 三条 ✓ RAW 67-76、TRAINED ASSASSIN ✓ RAW 92-95、MEDIKIT ✓ RAW 279-283——两条 Wahapedia 来源条目与官方逐字一致，可靠性疑虑解除，记录备查）。

### 计谋/装备/令牌
- 4 战略（THE EMPEROR PROTECTS、FERVENT BRAWL、ZEALOUS PERSECUTION、RALLY THE FLOCK）＋4 交火（ROSARIUS、ARDENT ERADICATION、REDEEMED THROUGH FIRE、UNWAVERING DEVOTION）文本与 fluff 一致。
- FR[0] Blaze：总则＋*Blaze 脚注（含勘误改文 “If you inflict damage with any critical successes…” ✓）一致，bullet 展平记录。
- FR[1] Ministorum Sermon：官方为总则卡（RAW 313-327）＋续段两段（RAW 379-385、386-389，印于 FERVENT BRAWL 卡旁）；数据集四段合并、逐字一致（含勘误后 “Normal and Critical Dmg of 4 or more” 段 ✓）。
- 4 装备：SANCTIFICATION ORBS 官方为装备卡＋续卡（RAW 456-484），数据集合并逐字一致；PURITY SEALS、ECCLESIARCHY TEXTS（3D6 勘误 ✓）、IMPERIAL CULT SYMBOLS 逐字一致。
- 12 令牌双向一致；数据集 tokens[9] 名为 “Purity Seals”（官方 “Purity Seals token”，RAW 400-401）——令牌名缺 “ token” 后缀，名字段不可覆盖，记录。

### 措辞差异（不覆盖，记录）
1. Wreathed 脚注记号 ¹ vs *（见上）；Twin Torrent 同为上标 ¹（RAW 128-137），数据集 “Twin Torrent*”＋脚注全文收录（内容逐字一致，含勘误后首句 ✓）。
2. FR[0] Blaze、Cherub 等 bullet 展平（官方 RAW 306-309、68-76）。
3. 武器 rules 数组星号 “Blaze *”（官方 “Blaze*”）——数组不可覆盖。

### ERRATA/RULES COMMENTARY
- ERRATA FEBRUARY '26：LEAD THE PROCESSION 第三句改文 ✓ 正文与数据集一致。
- PREVIOUS ERRATAS 12 条（Blaze 首句、Sermon 末段、UNWAVERING DEVOTION 尾句、RALLY THE FLOCK 第二句、ECCLESIARCHY TEXTS 3D6、TWIN TORRENT 首句、NULL SKULL 4“、DEFEND THE FAITH、LEAD THE PROCESSION 首二句、CHERUB 第二 bullet、IMPERIAL CULT DEVOTION 首句、CULT ICON 4”、CONVERSION FIELD 删段）均已并入现行正文且数据集一致 ✓。
- PREVIOUS RULES COMMENTARIES 3 条问答（Commanding Declamation 与“不照做即取消激活”类规则交互、被制止者是否保持警戒、CP 不退还）→ 覆盖层 append 至 faq（数据集原为空）。
