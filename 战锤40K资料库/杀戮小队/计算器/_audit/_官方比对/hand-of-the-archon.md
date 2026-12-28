# 官方比对：hand-of-the-archon（Hand of the Archon 总督之手）

官方档：`kt_data/official/hand-of-the-archon.txt`（eng_28-10_kill_team_team_rules_hand_of_the_archon…，pdf 14 页，last-modified 2026-10-26，含 ERRATA OCTOBER '26 与 PREVIOUS ERRATAS；无 RULES COMMENTARY 节）
数据集：`kt_data/teams/hand-of-the-archon.json`（source=merged，9 特工）

## 一行结论
比对条目数：约 90（9 特工全部武器 20 件/属性/能力 15 条＋3 阵营规则＋8 计谋＋4 装备＋9 令牌＋10 条勘误核验）｜数值不一致：0｜名单缺失：0（双向；Archsybarite 官方本版无数据卡，见 R1）｜文本滞后：1（Adrenalight，已覆盖）｜措辞差异：6

## 武器面板小计：一致（9 卡特工 13 种面板 20 行全一致；Archsybarite 7 件武器官方无面板可核，见 R1；多档位：Splinter cannon focused/sweeping；星号脚注 Tangle*、Stinger*、Flay* 均有脚注文本）

## 明细

### 特工属性（9/9 有卡特工一致）
九名卡面特工均为 2/7"/4+/8/⌀25mm（官方 RAW 19-24、36-41、49-55、68-72、83-87、107-111、124-130、143-147、173-177、184-190；LAYOUT 671-687、690-706、711-727、730-749、750-768、771-784、789-806、809-827、828-842、845-856、859-871）。**R1 待定：Kabalite Archsybarite（数据集 2/7"/4+/9/⌀25mm）官方本版 PDF 无数据卡**——RAW 与 LAYOUT 均无此特工卡（卡数 11=9 特工×双面），仅选军节列出其武器选项（RAW 240-247、569-585；LAYOUT 884-892、1173-1180）。属性与 7 件武器（Blast pistol 4 3+ 3/4 R8 Piercing 2／Splinter pistol／Splinter rifle／Agoniser 4 3+ 3/5 Brutal, Lethal 5+, Shock／Array of blades／Power weapon 4 3+ 4/6 Lethal 5+／Venom blade 4 3+ 4/5 Lethal 4+）无法对官方核对，数据集保留两源转录，标待定。

### 武器面板逐件核对（有卡 20 行全一致）
Splinter pistol 4 3+ 2/4 R8, Lethal 5+；Razorflail 4 2+ 4/5 Brutal, Tangle*；Stinger pistol 4 3+ 3/5 R8, Lethal 5+, Stinger*；Array of blades 3 3+ 3/4；Splinter rifle 4 3+ 2/4 Lethal 5+；Stim-needler 4 3+ 0/0 R3, Lethal 3+, Stun；Razorwing 4 4+ 1/2 Saturate, Seek, Silent；Shardcarbine 4 2+ 2/2 Devastating 2, Lethal 5+；Blaster 4 3+ 4/5 Piercing 2；Shredder 4 3+ 4/5 Rending, Torrent 2"；Pain sculptors 4 3+ 4/5 Ceaseless, Flay*；Dark lance 4 3+ 6/7 Heavy (Dash only), Piercing 2；Splinter cannon (focused) 5 3+ 3/5；(sweeping) 4 3+ 3/5 Heavy (Dash only), Lethal 5+, Torrent 1"。官方有而数据集无：无；反向：无。

### 能力/动作（双向一致，除滞后条）
Brutal Display、Crimson Duellist、*Tangle、*Stinger、TORMENT GRENADE、Sadistic Competition、Combat Drugs（Adrenalight 见滞后条）、ADMINISTER DRUG、Omen、Merciless Hunter、MARK、Insensible to Pain、*Flay——名单双向一致。

### 滞后（已覆盖）：Combat Drugs 第二条 Adrenalight
- 数据集（两转录源同）："Adrenalight: In the Ready step of each Strategy phase, you can select one friendly operative…"（＝PREVIOUS ERRATAS RAW 469-473 所载改文）。
- 现行正文（RAW 120-121、LAYOUT 763-764）："Adrenalight: STRATEGIC GAMBIT. Select one friendly operative that has this COMBAT DRUG to gain one of your Pain tokens."——正文与勘误记录矛盾，按红线以现行正文为准（实质差异：触发时机）。→ 覆盖层替换 operatives[4].abilities[0].text.en（整段现行正文逐字，bullet 保留）。

### R1 待定（不覆盖）：Archsybarite 本版官方文档无数据卡（已核验，非图像缺失）
- **核验（2026-12-28）**：按 _index.json 的 source_url 重新下载本版 PDF（sha256 与存档一致），pdftotext 两种模式＋pdftoppm 渲染人工查验：11 个数据卡卡面全部为文本且属其余 9 特工（第 1-3 页），无富余卡面；第 11 页 ARCHSYBARITE 仅背景短文，第 12/14 页为背景/封底，**无图像卡面**。核验记录已追加至 `kt_data/official/hand-of-the-archon.txt` 末尾"ARCHSYBARITE 卡面核验"段。即本版官方文档整体撤下了大副数据卡。
- Cunning：数据集文本＝PREVIOUS ERRATAS 改文（首句 "In the Gambit step of each Strategy phase…you gain 1CP."＋末句 "Ignore each STRATEGIC GAMBIT from the mission pack (if any) when determining this."，RAW 457-464），现行正文无此卡，无法核对，标待定。
- Torturous Vision：PREVIOUS ERRATAS 仅记 "'Torturous Vision' additional rule added"（RAW 455-456）未附文本；现行正文无卡。数据集文本无从逐字核对，标待定。
- 属性（2/7"/4+/9/⌀25mm）与 7 件武器面板同上待定；7 件武器与第 13 页选军武器示意图的选项清单（Blast pistol/venom blade、Splinter pistol/venom blade、Splinter pistol/agoniser、Splinter pistol/power weapon、Splinter rifle/array of blades）完全对应，名单层面与官方一致。数据集保留两源数据，官方无现行反证。

### 计谋/装备/令牌
- 4 战略（BLADE ARTISTS、MERCILESS SADISTS、FROM DARKNESS, DEATH、DENIZENS OF NIGHT）＋4 交火（CRUEL DECEPTION、HEINOUS ARROGANCE、DEVIOUS SCHEME、PREY ON THE WOUNDED）文本与 fluff 一致；ERRATA OCTOBER '26 两处（MERCILESS SADISTS、PREY ON THE WOUNDED 的 "was wounded at the start of the action"）均已并入正文且数据集一致 ✓。
- 4 装备（CHAIN SNARE、TOXIN COATING、WICKED BLADES、REFINED POISON）正文一致（CHAIN SNARE 末句含勘误改文 ✓）；POWER FROM PAIN 第二段第二句含勘误改文 ✓、Stimulated Senses 效果含勘误改文 ✓。
- 9 令牌（Pain tokens (Values 1 & 2)、Brutal Display token、Poison token、Toxin Coating token、Refined Poison token、Sadistic Competition token、Omen token、Hypex token、Painbringer token）与 MARKER/TOKEN GUIDE（RAW 301-316、LAYOUT 938-958）双向一致。

### 措辞差异（不覆盖，记录）
1. CHAIN SNARE：数据集 "activation / counteraction"（斜杠两侧空格），官方 "activation/counteraction"（RAW 382、LAYOUT 1034）。
2. MARK：数据集末句缺句号（官方 RAW 105）。
3. Combat Drugs/ADMINISTER DRUG/Omen：官方 bullet 点在数据集展平丢失（RAW 117-122、76-79、92-96）；FR[0] Power From Pain 的 bullet 写作 "-"（官方 "•"，RAW 200-205）。
4. 武器 rules 数组星号写法 "Tangle *"/"Stinger *"/"Flay *"（官方脚注星号紧贴 "Tangle*" 等，RAW 27、43、163）——数组不可覆盖。
5. RIFLES 规则名与正文一致 ✓（FR[2]）。

### ERRATA/RULES COMMENTARY
- ERRATA OCTOBER '26：2 条（MERCILESS SADISTS、PREY ON THE WOUNDED）均已并入正文、数据集一致 ✓。
- PREVIOUS ERRATAS 10 条：8 条已并入正文且数据集一致（Crimson Duellist 双 Fight、Razorwing Atk 4、DENIZENS OF NIGHT、CRUEL DECEPTION、PFP 第二段第二句、Stimulated Senses、CHAIN SNARE 末句、Torturous Vision 加入）；1 条（CUNNING）与 1 条（COMBAT DRUGS/Adrenalight）与现行正文矛盾（见滞后条与 R1），按红线以正文为准。
- 本 PDF 无 RULES COMMENTARY；数据集 faq=[] 正确。
