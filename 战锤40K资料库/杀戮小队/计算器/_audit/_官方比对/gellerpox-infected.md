# 官方比对：gellerpox-infected（Gellerpox Infected 盖拉痘疫感染者）

官方档：`kt_data/official/gellerpox-infected.txt`（eng_28-10_kill_team_team_rules_gellerpox_infected…，pdf 15 页，last-modified 2026-10-26，含 ERRATA OCTOBER '26 与 PREVIOUS ERRATAS）
数据集：`kt_data/teams/gellerpox-infected.json`（source=merged，9 特工）

## 一行结论
比对条目数：约 45（9 特工全部武器/属性/能力＋4 阵营规则＋8 计谋＋4 装备）｜数值不一致：0｜名单缺失：0｜文本滞后：0（1 条待定）｜措辞差异：4

## 武器面板小计：一致（9/9 特工；多档位：Pyregut standard/deluge、Mutant claw & tentacles slashing/swiping、Mutant fist and cleaver lopping blow/slashing；星号脚注 Engineered*、Swipe*、Feast* 均以独立能力呈现且一致；Acid spit 的“1\" Devastating 1”罕见规则形态两边一致）

## 明细

### 特工属性（9/9 一致）
Vulgar 2/5"/5+/21/⌀40mm；Bloatspawn/Fleshscreamer/Lumberghast 2/5"/5+/20/⌀40mm；Mutant 2/5"/5+/7/⌀25mm；Glitchling 2/6"/6+/3/⌀25mm；Cursemite/Eyestinger Swarm 2/6"/6+/2/⌀25mm；Sludge-Grub 2/4"/6+/2/⌀25mm（官方 RAW 12-17、50-56、69-76、83-90、108-114、124-131、146-152、164-170、186-191、205-213）。

### 武器面板逐件核对
- Vulgar：Pyregut (standard) 5 2+ 3/3 R6" Saturate, Torrent 2"；Pyregut (deluge) 5 2+ 3/3 R4" Saturate, Seek Light；Fleshmelded weapons 5 3+ 4/5 Engineered* ✓（RAW 31-33）。
- Bloatspawn：Mutant tentacles 5 4+ 3/4 R3" Torrent 1"；Mutant claw & tentacles (slashing) 6 4+ 3/4；(swiping) 4 4+ 3/4 Swipe* ✓（RAW 59-63）。
- Fleshscreamer：Mutant fist and cleaver (lopping blow) 1 3+ 8/9 Lethal 5+；(slashing) 5 4+ 5/6 ✓（RAW 116-119）。
- Lumberghast：Mutant claw 4 4+ 6/7 Brutal ✓（RAW 79）。
- Mutant：Frag grenade 4 4+ 2/4 R6" Blast 2", Limited 1, Saturate；Heavy axe 3 4+ 4/5 Brutal；Improvised weapon 4 4+ 3/4 Ceaseless ✓（RAW 133-135）。
- Glitchling：Diseased effluence 4 4+ 2/2 R6"；Diseased nippers 3 4+ 1/2 ✓（RAW 92-93）。
- Cursemite：Bloodsucking proboscis 2 4+ 2/3 Rending, Feast* ✓（RAW 173）。
- Eyestinger Swarm：Swarm 5 6+ 0/0 R6" Stun；Sting 5 5+ 1/2 Shock ✓（RAW 154-155）。
- Sludge-Grub：Acid spit 4 4+ 2/2 R6" 1" Devastating 1, Piercing 1；Fanged maw 2 4+ 1/3 ✓（RAW 193-194）。
- 官方无数据集缺的武器/档位，反向亦无。

### 能力/动作（双向一致）
*Engineered、Spread the Glorious Gifts（三子弹点展平均在）、Tentacled Grasp、*Swipe、Spiked Charger、Daemonic、Small、Group Activation（GLITCHLING/MUTANT/MUTOID VERMIN 三变体）、Horrifying Shrieking、Gellercaust Masks、*Feast、Caustic Demise 文本均与官方逐字一致（RAW 7-11、34-48、18-23、64-68、80-82、94-106、120-123、136-144、174-176、202-205）。

### 阵营规则/计谋/装备（双向一致）
- 4 阵营规则全在数据集：TECHNO-CURSE（含三种 CURSE 的介绍＋Infection Range＋Symptom，RAW 273-284、214-248）、NIGHTMARE HULKS（RAW 289-308，含 OCT '26 勘误句）、REVOLTINGLY RESILIENT（RAW 313-319，4+ 勘误版）、MUTOID VERMIN（RAW 323-351）✓。
- 4 战略（PLAGUERIDDEN DETERMINATION、DRAWN TO THE HUM、BLESSINGS OF INFECTION、RUST EMANATIONS）＋4 交火（REVOLTING TECHNOLOGY、PUTRESCENT DEMISE、BARGE、FRIGHTENING ONSLAUGHT）＋4 装备（MUTOID VERMIN、MUTATED SYMPTOMS、POLLUTED STOCKPILE、PLAGUE BELLOWS）名单双向一致、正文与 fluff 一致。

### R2 待定（不覆盖）：官方 PDF 正文与自身 PREVIOUS ERRATAS 矛盾
- **MUTOID VERMIN（阵营装备）**：PREVIOUS ERRATAS（RAW 583-588）称改为“After revealing this equipment option, add four … operatives to your kill team for the battle. **You can select this equipment option up to twice per battle.**”，现行正文（RAW 491-493）与数据集均无末句“可选两次”——矛盾，标待定。**含义差异（该装备可否选两次）**，如裁定按勘误，需在 equipment.faction[0].text.en 末尾补句。

### ERRATA 核对
- ERRATA OCTOBER '26（NIGHTMARE HULKS 末句加 VULGRAR 排除）已并入正文与数据集 ✓（RAW 517-522 vs 正文 303-308）。
- PREVIOUS ERRATAS 其余各条（TECHNO-CURSE 全文、MUTOID VERMIN 阵营规则、REVOLTINGLY RESILIENT 4+、SMALL、CURSEMITE 加 Group Activation、MUTATED SYMPTOMS 末句、PLAGUE BELLOWS、PUTRESCENT DEMISE、DRAWN TO THE HUM、BLESSINGS OF INFECTION、RUST EMANATIONS）均已并入 ✓（MUTOID VERMIN 装备见 R2 待定）。

### 问答
- 本 PDF 无 RULES COMMENTARY/问答节（grep 验证），数据集 faq=[] 正确。

### 措辞差异（不覆盖，记录）
1. Spread the Glorious Gifts：数据集“as shown below”，官方“as shown opposite”（RAW 41，版面指代词）。
2. 数据集“TECHNO-CURSE ’s”（FR[0]）与“TECHNO - CURSE”（MUTATED SYMPTOMS）多余空格，官方均“TECHNO-CURSE’s”（RAW 281、465）。
3. Tentacled Grasp：数据集“activation / counteraction”斜杠两侧空格，官方“activation/counteraction”（RAW 23）。
4. 令牌：本 PDF 无 MARKER/TOKEN GUIDE 节（grep 验证），数据集 tokens=[] 正确（Techno-curse tokens 仅在规则文中提及）。

### 其他
- archetypes: Security/Seek & Destroy ✓（RAW 251）；选军表（RAW 253-269、683-701）、特工简介与引语（RAW 616-670）非比对范围。
