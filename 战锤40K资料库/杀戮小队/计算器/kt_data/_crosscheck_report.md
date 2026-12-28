# 杀戮小队两源数据核对报告

- 来源一 site：`kt_data/site/teams/*.json`（killteam.cn，特工 id＝`slug:序号`）
- 来源二 wahapedia：`kt_data/wahapedia/teams/*.json`（Wahapedia，特工 id＝`slug:锚点名`）
- 配对：特工按 `ordinal` 配对并校验 `name_en`，武器在特工内按顺序配对并校验 `name_en`；某源缺特工导致 ordinal 错位的队，在错位区段内按英文名重配并记录 alignment 说明。
- 归一化：去首尾空白、去星号前空格、弯直引号统一、连续空白压缩、忽略大小写；规则列表按集合比较，文本按全文比较。
- 裁定：只裁定数值与规则列表；文本类差异一律不影响数值。裁定依据只取本地官方存档原文；无官方依据的规则分歧标 **conflict**（合并时该值置 null）。
- 工具：`计算器/crosscheck.py`（无时间戳，同一输入两遍运行产物逐字节相同）。

## 总表

| 队 | 数值不一致 | 规则不一致 | 文本不一致 | 条目差异 | 合计 |
|---|---:|---:|---:|---:|---:|
| angel-of-death | 0 | 0 | 6 | 0 | 6 |
| battleclade | 0 | 0 | 2 | 0 | 2 |
| blades-of-khaine | 0 | 0 | 1 | 15 | 16 |
| blooded | 0 | 0 | 1 | 0 | 1 |
| brood-brother | 0 | 1 | 2 | 0 | 3 |
| canoptek-circle | 0 | 0 | 4 | 0 | 4 |
| celestian-insidiants | 0 | 1 | 3 | 1 | 5 |
| chaos-cult | 0 | 0 | 2 | 0 | 2 |
| corsair-voidscarred | 0 | 0 | 3 | 0 | 3 |
| death-korps | 0 | 0 | 1 | 2 | 3 |
| deathwatch | 0 | 0 | 7 | 0 | 7 |
| elucidian-starstrider | 0 | 0 | 3 | 0 | 3 |
| exaction-squad | 0 | 0 | 4 | 2 | 6 |
| exodite-dragon-masters | 0 | 0 | 4 | 15 | 19 |
| farstalker-kinband | 0 | 0 | 2 | 0 | 2 |
| fellgor-ravager | 0 | 0 | 1 | 0 | 1 |
| gellerpox-infected | 0 | 0 | 7 | 0 | 7 |
| goremonger | 0 | 0 | 6 | 0 | 6 |
| hand-of-the-archon | 0 | 0 | 3 | 0 | 3 |
| hearthkyn-salvager | 0 | 0 | 3 | 5 | 8 |
| hernkyn-yaegir | 0 | 1 | 3 | 0 | 4 |
| hierotek-circle | 0 | 0 | 4 | 0 | 4 |
| hunter-clade | 0 | 0 | 2 | 0 | 2 |
| imperial-navy-breacher | 0 | 0 | 3 | 4 | 7 |
| inquisitorial-agent | 0 | 0 | 5 | 0 | 5 |
| kasrkin | 0 | 0 | 2 | 0 | 2 |
| kommandos | 0 | 1 | 3 | 1 | 5 |
| legion-of-the-damned | 0 | 0 | 3 | 1 | 4 |
| legionary | 0 | 0 | 4 | 0 | 4 |
| mandrakes | 0 | 0 | 7 | 0 | 7 |
| murderwing | 0 | 0 | 9 | 0 | 9 |
| nemesis-claw | 0 | 0 | 6 | 1 | 7 |
| nobz-mob | 0 | 0 | 6 | 0 | 6 |
| novitiates | 0 | 2 | 2 | 0 | 4 |
| pathfinders | 0 | 0 | 5 | 0 | 5 |
| phobos-strike-team | 0 | 0 | 6 | 0 | 6 |
| plague-marines | 0 | 0 | 3 | 0 | 3 |
| ratlings | 0 | 0 | 4 | 0 | 4 |
| raveners | 0 | 0 | 7 | 0 | 7 |
| sanctifiers | 0 | 2 | 3 | 4 | 9 |
| scout-squad | 0 | 0 | 1 | 0 | 1 |
| spectre-squad | 0 | 0 | 5 | 0 | 5 |
| tempestus-aquilons | 0 | 0 | 5 | 8 | 13 |
| vespid-stingwings | 0 | 0 | 3 | 2 | 5 |
| void-dancer-troupe | 0 | 0 | 2 | 0 | 2 |
| warpcoven | 0 | 0 | 3 | 0 | 3 |
| wolf-scouts | 0 | 0 | 4 | 0 | 4 |
| wrecka-krew | 0 | 0 | 5 | 0 | 5 |
| wyrmblade | 0 | 0 | 3 | 0 | 3 |
| xv26-stealth-battlesuits | 0 | 0 | 5 | 0 | 5 |
| **全库合计（50 队）** | **0** | **8** | **188** | **61** | **257** |

## 裁定（数值与规则列表）

1. **[brood-brother]** `operatives[7].weapons[0]|rules`（Sniper rifle (concealed)）
   - site＝["Devastating 3", "Heavy", "Silent", "Conceal ed Position *"]
   - wahapedia＝["Devastating 3", "Heavy", "Silent", "Concealed Position*"]
   - 裁定：取 wahapedia
   - 依据：官方原文（下载PDF_2026-10/exaction_online_rules_jun26.txt:196）武器规则名写作 “Concealed Position*”，脚注作 “*Concealed Position: …”，无内部空格；site 版 “Conceal ed Position *” 为解析断词错误。
   - 采用值：["Devastating 3", "Heavy", "Silent", "Concealed Position*"]

2. **[celestian-insidiants]** `operatives[3].weapons[1]|rules`（Hand flamer (deluge)）
   - site＝["Saturate", "Seek Light", "Torrent 0\" 1"]
   - wahapedia＝["Saturate", "Seek Light", "Torrent 0\"*"]
   - 裁定：取 wahapedia
   - 依据：官方原文（咒缚军团/原始抓取_2026-12-14/02_gw_raw.txt:24）同类写作 “Torrent 0”*”，脚注 “*Note that Torrent 0” means you cannot select secondary targets …”；官方强蛮人暴群（03_gw_kill_team_team_rules_nobz_mob_raw.txt:159）亦作 “Torrent 0”, Burn*”。佐证：site 本队数据里同名脚注被解析为一条 kind=note 能力，其正文同样是 “1 Note that Torrent 0” means you cannot select secondary targets …”（与官方 “*Note that…” 逐字同文），证明 “1” 即官方脚注星号之误读。
   - 采用值：["Saturate", "Seek Light", "Torrent 0\"*"]

3. **[hernkyn-yaegir]** `operatives[5].weapons[0]|rules`（Magna-coil rifle (concealed)）
   - site＝["Devastating 3", "Heavy", "Piercing 1", "Silent", "Conceal ed Position *"]
   - wahapedia＝["Devastating 3", "Heavy", "Piercing 1", "Silent", "Concealed Position*"]
   - 裁定：取 wahapedia
   - 依据：同上：官方原文规则名 “Concealed Position*” 无内部空格；site 版 “Conceal ed Position *” 为解析断词错误。
   - 采用值：["Devastating 3", "Heavy", "Piercing 1", "Silent", "Concealed Position*"]

4. **[kommandos]** `operatives[10].weapons[0]|rules`（Scoped big shoota (concealed)）
   - site＝["Devastating 2", "Heavy", "Silent", "Conceal ed Position *"]
   - wahapedia＝["Devastating 2", "Heavy", "Silent", "Concealed Position*"]
   - 裁定：取 wahapedia
   - 依据：同上：官方原文规则名 “Concealed Position*” 无内部空格；site 版 “Conceal ed Position *” 为解析断词错误。
   - 采用值：["Devastating 2", "Heavy", "Silent", "Concealed Position*"]

5. **[novitiates]** `operatives[1].weapons[0]|rules`（Condemnor stakethrower）
   - site＝["Devastating 2", "Piercing Crits 1", "Silent", "Anti- PSYKER *"]
   - wahapedia＝["Devastating 2", "Piercing Crits 1", "Silent", "Anti-PSYKER*"]
   - 裁定：取 wahapedia（主会话裁定）
   - 依据：site “Anti- PSYKER *” 是把脚注星号拆成了 “ *”（词中多空格＋星号脱离词尾），该规则不存在带数值的 “Anti-PSYKER 1” 写法，星号为脚注标记；wahapedia “Anti-PSYKER*” 保留了星号。与官方原文已核实的同类 site 星号错误（Concealed Position*、Torrent 0”*）同构。
   - 采用值：["Devastating 2", "Piercing Crits 1", "Silent", "Anti-PSYKER*"]

6. **[novitiates]** `operatives[1].weapons[1]|rules`（Null rod）
   - site＝["Shock", "Anti- PSYKER *"]
   - wahapedia＝["Shock", "Anti-PSYKER*"]
   - 裁定：取 wahapedia（主会话裁定）
   - 依据：同上：site “Anti- PSYKER *” 为脚注星号拆分（“ *”），不存在数值型 “Anti-PSYKER 1” 写法；取 wahapedia “Anti-PSYKER*”。
   - 采用值：["Shock", "Anti-PSYKER*"]

7. **[sanctifiers]** `operatives[2].weapons[1]|rules`（Twin hand flamers (twin torrent)）
   - site＝["Saturate", "Torrent 0\"", "Twin Torrent 1", "Blaze *"]
   - wahapedia＝["Saturate", "Torrent 0\"", "Twin Torrent*", "Blaze*"]
   - 裁定：取 wahapedia（主会话裁定）
   - 依据：site “Twin Torrent 1” 是把脚注星号误读成了 “ 1”（对照同列表内真实数值规则 “Limited 1” 的写法，Twin Torrent 无数值档），规则体系不存在 “Twin Torrent 1”；wahapedia “Twin Torrent*” 保留星号。与官方原文已核实的同类错误（Torrent 0”*）同构。
   - 采用值：["Saturate", "Torrent 0\"", "Twin Torrent*", "Blaze*"]

8. **[sanctifiers]** `operatives[6].weapons[1]|rules`（Wreathe in fire）
   - site＝["Blast 1\"", "Limited 1", "Wreathed 1", "Blaze *"]
   - wahapedia＝["Blast 1\"", "Limited 1", "Wreathed*", "Blaze*"]
   - 裁定：取 wahapedia（主会话裁定）
   - 依据：site “Wreathed 1” 是把脚注星号误读成了 “ 1”，规则体系不存在 “Wreathed 1” 数值档；wahapedia “Wreathed*” 保留星号。与官方原文已核实的同类错误（Torrent 0”*）同构。
   - 采用值：["Blast 1\"", "Limited 1", "Wreathed*", "Blaze*"]

## 分歧明细

### angel-of-death（数值 0／规则 0／文本 6／条目 0）

#### 文本不一致（6 处）

1. [wording] `equipment.faction[3]|text`（AUSPEX）
   - site.en＝Once per turning point, when a friendly ANGEL OF DEATH operative performs the Shoot action and you’re selecting a valid target, you can use this rule. If you do, until the end of the activation / counteraction, enemy operatives within 8" of that friendly operative cannot be obscured.
   - wahapedia.en＝Once per turning point, when a friendly ANGEL OF DEATH operative performs the Shoot action and you’re selecting a valid target, you can use this rule. If you do, until the end of the activation/counteraction, enemy operatives within 8" of that friendly operative cannot be obscured.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[0]|text`（Chapter Tactics）
   - site.en＝Each Space Marine Chapter is a martial brotherhood with its own combat philosophies, suited to the unique skills and temperaments of its battle-brothers. These tenets of war may be clothed in esoteric rituals built up over thousands of years, but remain as brutally effective as when they were first laid down. ⏎ When selecting your kill team, select a primary and secondary CHAPTER TACTIC for friendly ANGEL OF DEATH operatives to gain for the battle. Multiple instances of the same CHAPTER TACTIC aren’t cumulative. ⏎ Designer’s Note: If you’re playing a series of games, i.e. a campaign or tournament, you must select the same primary and secondary CHAPTER TACTIC for every battle (you can still change the secondary with the Adaptive Tactics strategy ploy). ⏎ 1. AGGRESSIVE This operative’s melee weapons have the Rending weapon rule. ⏎ 2. DUELLER Whenever this operative is fighting or retaliating, each of your normal successes can block one unresolved critical success (unless the enemy operative’s weapon has the Brutal weapon rule). ⏎ 3. RESOLUTE You can ignore any changes to this operative’s APL stat and it isn’t affected by enemy operatives’ Shock weapon rule. ⏎ 4. STEALTHY Whenever an operative is shooting this operative, if you can retain any cover saves, you can retain one additional cover save, or you can retain one cover save as a critical success instead. This isn’t cumulative with improved cover saves from Vantage terrain. ⏎ 5. MOBILE This operative can perform the Fall Back action for 1 less AP. This operative can perform the Charge action while within control range of an enemy operative, and can leave that operative’s control range to do so (but then normal requirements for that move apply). ⏎ 6. HARDY Whenever an operative is shooting this operative, defence dice results of 5+ are critical successes. ⏎ 7. SHARPSHOOTER Whenever this operative is shooting during an activation in which it hasn’t performed the Charge, Fall Back or Reposition action, its bolt weapons have the Accurate 1 and Severe weapon rules ⏎ 8. SIEGE SPECIALIST This operative’s ranged weapons have the Saturate weapon rule. Whenever this operative is fighting or retaliating, enemy operatives cannot assist.
   - wahapedia.en＝When selecting your kill team, select a primary and secondary CHAPTER TACTIC for friendly ANGEL OF DEATH operatives to gain for the battle. Multiple instances of the same CHAPTER TACTIC aren’t cumulative. ⏎ Designer’s Note: If you’re playing a series of games, i.e. a campaign or tournament, you must select the same primary and secondary CHAPTER TACTIC for every battle (you can still change the secondary with the Adaptive Tactics strategy ploy). ⏎ 1. AGGRESSIVE ⏎ This operative’s melee weapons have the Rending weapon rule. ⏎ 2. DUELLER ⏎ Whenever this operative is fighting or retaliating, each of your normal successes can block one unresolved critical success (unless the enemy operative’s weapon has the Brutal weapon rule). ⏎ 3. RESOLUTE ⏎ You can ignore any changes to this operative’s APL stat and it isn’t affected by enemy operatives’ Shock weapon rule. ⏎ 4. STEALTHY ⏎ Whenever an operative is shooting this operative, if you can retain any cover saves, you can retain one additional cover save, or you can retain one cover save as a critical success instead. This isn’t cumulative with improved cover saves from Vantage terrain. ⏎ 5. MOBILE ⏎ This operative can perform the Fall Back action for 1 less AP. ⏎ This operative can perform the Charge action while within control range of an enemy operative, and can leave that operative’s control range to do so (but then normal requirements for that move apply). ⏎ 6. HARDY ⏎ Whenever an operative is shooting this operative, defence dice results of 5+ are critical successes. ⏎ 7. SHARPSHOOTER ⏎ Whenever this operative is shooting during an activation in which it hasn’t performed the Charge, Fall Back or Reposition action, its bolt weapons have the Accurate 1 and Severe weapon rules ⏎ 8. SIEGE SPECIALIST ⏎ This operative’s ranged weapons have the Saturate weapon rule. Whenever this operative is fighting or retaliating, enemy operatives cannot assist.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[1]|text`（Astartes）
   - site.en＝These genetically modified superhumans are made for one purpose: war. ⏎ During each friendly ANGEL OF DEATH operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions, a bolt weapon must be selected for at least one of them, and if it’s a bolt sniper rifle or heavy bolter, 1 additional AP must be spent for the second action if both actions are using that weapon. ⏎ Each friendly ANGEL OF DEATH operative can counteract regardless of its order.
   - wahapedia.en＝During each friendly ANGEL OF DEATH operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions, a bolt weapon must be selected for at least one of them, and if it’s a bolt sniper rifle or heavy bolter, 1 additional AP must be spent for the second action if both actions are using that weapon. ⏎ Each friendly ANGEL OF DEATH operative can counteract regardless of its order.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `operatives[1].abilities[0]|text`（Doctrine Warfare）
   - site.en＝You can do each of the following once per battle: Whenever you would use the Combat Doctrine strategy ploy and then select Assault, if this operative is in the killzone, it costs you 0CP. Whenever you would use the Combat Doctrine strategy ploy and then select Tactical, if this operative is in the killzone, it costs you 0CP.
   - wahapedia.en＝You can do each of the following once per battle: When you would use the Combat Doctrine strategy ploy and then select Assault, if this operative is in the killzone, it costs you 0CP. When you would use the Combat Doctrine strategy ploy and then select Tactical, if this operative is in the killzone, it costs you 0CP.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
5. [wording] `operatives[2].abilities[0]|text`（Doctrine Warfare）
   - site.en＝You can do each of the following once per battle: Whenever you would use the Combat Doctrine strategy ploy and then select Devastator, if this operative is in the killzone, it costs you 0CP. Whenever you would use the Combat Doctrine strategy ploy and then select Tactical, if this operative is in the killzone, it costs you 0CP.
   - wahapedia.en＝You can do each of the following once per battle: When you would use the Combat Doctrine strategy ploy and then select Devastator, if this operative is in the killzone, it costs you 0CP. When you would use the Combat Doctrine strategy ploy and then select Tactical, if this operative is in the killzone, it costs you 0CP.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
6. [wording] `operatives[3].abilities[0]|text`（Grenadier）
   - site.en＝This operative can use frag and krak grenade s (see universal equipment). Doing so doesn’t count towards any limited uses you have (i.e. if you also select those grenades from equipment for other operatives). Whenever it’s doing so, improve the Hit stat of that weapon by 1.
   - wahapedia.en＝This operative can use frag and krak grenades (see universal equipment). Doing so doesn’t count towards any limited uses you have (i.e. if you also select those grenades from equipment for other operatives). Whenever it’s doing so, improve the Hit stat of that weapon by 1.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### battleclade（数值 0／规则 0／文本 2／条目 0）

#### 文本不一致（2 处）

1. [wording] `faction_rules[0]|text`（Noospheric Network）
   - site.en＝Servitors are yoked to their Tech-Priest masters by an invisible web of control. This noospheric network enables servitors to be rapidly reorganised, transferring processing power to other thralls who might better serve the Tech-Priests’ immediate wishes. While some are left to conform to their basic programming, others are instructed with key tasks that must be fulfilled for the glory of the Machine God. ⏎ Once during each friendly BATTLECLADE SERVITOR operative’s activation, before or after it performs an action, you can spend 1AP to TRANSFER POWER. ⏎ After that activation, you can NETWORK COUNTERACT with one other friendly BATTLECLADE SERVITOR operative before your opponent activates. Whenever you NETWORK COUNTERACT with a friendly operative, first select its order. It can then perform a 1AP action for free, but cannot move more than 2" during that action. Once it’s done so, your opponent then activates as normal. ⏎ An operative cannot TRANSFER POWER or NETWORK COUNTERACT if it has an APL stat of less than 2 (e.g. if the stat has been changed to less than 2 by a rule). NETWORK COUNTERACT is a counteraction, but the operative doesn’t need to be expended with an Engage order to do it. That means if they’re ready when they NETWORK COUNTERACT, they can still be activated as normal later in the turning point. An operative that does NETWORK COUNTERACT cannot do so again, or counteract, during the same turning point.
   - wahapedia.en＝Once during each friendly BATTLECLADE SERVITOR operative’s activation, before or after it performs an action, you can spend 1AP to TRANSFER POWER. ⏎ After that activation, you can NETWORK COUNTERACT with one other friendly BATTLECLADE SERVITOR operative before your opponent activates. Whenever you NETWORK COUNTERACT with a friendly operative, first select its order. It can then perform a 1AP action for free, but cannot move more than 2" during that action. Once it’s done so, your opponent then activates as normal. ⏎ An operative cannot TRANSFER POWER or NETWORK COUNTERACT if it has an APL stat of less than 2 (e.g. if the stat has been changed to less than 2 by a rule). NETWORK COUNTERACT is a counteraction, but the operative doesn’t need to be expended with an Engage order to do it. That means if they’re ready when they NETWORK COUNTERACT, they can still be activated as normal later in the turning point. An operative that does NETWORK COUNTERACT cannot do so again, or counteract, during the same turning point.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `ploys.firefight[1]|text`（REMOTE ACCESS）
   - site.en＝Use this firefight ploy during a friendly BATTLECLADE TECH-PRIEST operative’s activation. Once during that activation, you can use one of the following rules: That operative doesn’t require a marker to be within its control range to perform a mission action that usually requires this (this takes precedence over that action’s conditions). Instead, the marker must be within 4" of it and no enemy operatives can contest that marker. However, you can ignore enemy operatives within control range of other friendly BATTLECLADE operatives when determining this. That operative doesn’t require a hatchway ’s access point to be within its control range to perform an Operate Hatch action. Instead, that access point must be within 4" of it.
   - wahapedia.en＝Use this firefight ploy during a friendly BATTLECLADE TECH-PRIEST operative’s activation. Once during that activation, you can use one of the following rules: That operative doesn’t require a marker to be within its control range to perform a mission action that usually requires this (this takes precedence over that action’s conditions). Instead, the marker must be within 4" of it and no enemy operatives can contest that marker. However, you can ignore enemy operatives within control range of other friendly BATTLECLADE operatives when determining this. That operative doesn’t require a hatchway’s access point to be within its control range to perform an Operate Hatch action. Instead, that access point must be within 4" of it.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### blades-of-khaine（数值 0／规则 0／文本 1／条目 15）

- 说明：wahapedia 无 ploys.strategic_asset 类别（site 15 条），该类未跨源比对

#### 文本不一致（1 处）

1. [wording] `faction_rules[0]|text`（Aspect Techniques）
   - site.en＝Aspect Warriors are trained in myriad killing techniques, parrying blows and acrobatic movements. These are as breathtaking to behold as they are lethal to their foes. ⏎ Each ASPECT TECHNIQUE is in a category: Dire Avenger, Howling Banshee and Striking Scorpion. Each ASPECT TECHNIQUE can only be used with a friendly operative that has the matching Aspect keyword, and each will specify when it can be used and what its effects are. In addition: ⏎ - You cannot use more than one ASPECT TECHNIQUE per activation or counteraction. ⏎ - You cannot use each ASPECT TECHNIQUE more than once per turning point. ⏎ - If every friendly BLADES OF KHAINE operative selected for deployment has the same Aspect keyword (e.g. STRIKING SCORPION), you cannot use each ASPECT TECHNIQUE more than twice per turning point (instead of once).
   - wahapedia.en＝Each ASPECT TECHNIQUE is in a category: Dire Avenger, Howling Banshee and Striking Scorpion. Each ASPECT TECHNIQUE can only be used with a friendly operative that has the matching Aspect keyword, and each will specify when it can be used and what its effects are. In addition: ⏎ You cannot use more than one ASPECT TECHNIQUE per activation or counteraction. ⏎ You cannot use each ASPECT TECHNIQUE more than once per turning point. ⏎ If every friendly BLADES OF KHAINE operative selected for deployment has the same Aspect keyword (e.g. STRIKING SCORPION), you cannot use each ASPECT TECHNIQUE more than twice per turning point (instead of once).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。

#### 条目差异（15 处）

1. [missing_waha] `ploys.strategic_asset[0]`（THE SLICING HURRICANE）
   - 仅 site 有：THE SLICING HURRICANE
   - 判定：wahapedia 缺该条目；合并以 site 为准。
2. [missing_waha] `ploys.strategic_asset[1]`（DEATH OF A THOUSAND BLADES）
   - 仅 site 有：DEATH OF A THOUSAND BLADES
   - 判定：wahapedia 缺该条目；合并以 site 为准。
3. [missing_waha] `ploys.strategic_asset[2]`（VIGILANCE OF THE AVENGER）
   - 仅 site 有：VIGILANCE OF THE AVENGER
   - 判定：wahapedia 缺该条目；合并以 site 为准。
4. [missing_waha] `ploys.strategic_asset[3]`（UNSTINTING, IMMOVABLE）
   - 仅 site 有：UNSTINTING, IMMOVABLE
   - 判定：wahapedia 缺该条目；合并以 site 为准。
5. [missing_waha] `ploys.strategic_asset[4]`（RAGING HEAT OF THE DYING FLAME）
   - 仅 site 有：RAGING HEAT OF THE DYING FLAME
   - 判定：wahapedia 缺该条目；合并以 site 为准。
6. [missing_waha] `ploys.strategic_asset[5]`（THE WOE）
   - 仅 site 有：THE WOE
   - 判定：wahapedia 缺该条目；合并以 site 为准。
7. [missing_waha] `ploys.strategic_asset[6]`（RAIN OF TEARS）
   - 仅 site 有：RAIN OF TEARS
   - 判定：wahapedia 缺该条目；合并以 site 为准。
8. [missing_waha] `ploys.strategic_asset[7]`（ACROBATIC）
   - 仅 site 有：ACROBATIC
   - 判定：wahapedia 缺该条目；合并以 site 为准。
9. [missing_waha] `ploys.strategic_asset[8]`（SCREAM-THAT-STEALS）
   - 仅 site 有：SCREAM-THAT-STEALS
   - 判定：wahapedia 缺该条目；合并以 site 为准。
10. [missing_waha] `ploys.strategic_asset[9]`（SHRIEK-THAT-KILLS）
   - 仅 site 有：SHRIEK-THAT-KILLS
   - 判定：wahapedia 缺该条目；合并以 site 为准。
11. [missing_waha] `ploys.strategic_asset[10]`（PATIENT STALK, SUDDEN BLOW）
   - 仅 site 有：PATIENT STALK, SUDDEN BLOW
   - 判定：wahapedia 缺该条目；合并以 site 为准。
12. [missing_waha] `ploys.strategic_asset[11]`（STRIKE AND FADE）
   - 仅 site 有：STRIKE AND FADE
   - 判定：wahapedia 缺该条目；合并以 site 为准。
13. [missing_waha] `ploys.strategic_asset[12]`（SCORPION’S EYE）
   - 仅 site 有：SCORPION’S EYE
   - 判定：wahapedia 缺该条目；合并以 site 为准。
14. [missing_waha] `ploys.strategic_asset[13]`（MERCILESS STRIKES）
   - 仅 site 有：MERCILESS STRIKES
   - 判定：wahapedia 缺该条目；合并以 site 为准。
15. [missing_waha] `ploys.strategic_asset[14]`（ONE WITH THE GLOOM）
   - 仅 site 有：ONE WITH THE GLOOM
   - 判定：wahapedia 缺该条目；合并以 site 为准。


### blooded（数值 0／规则 0／文本 1／条目 0）

#### 文本不一致（1 处）

1. [wording] `faction_rules[0]|text`（Blooded）
   - site.en＝he Blooded seek to earn the favour of malign warp entities by hurling themselves into combat and slaying the most potent foes. Should they die in the attempt, their souls may serve as acceptable sacrifices. ⏎ You gain one Blooded token: ⏎ - In the Ready step of each Strategy phase. ⏎ - The first time an enemy operative is incapacitated during each turning point. ⏎ - The first time a friendly operative is incapacitated within 6" of an enemy operative during each turning point. ⏎ As a STRATEGIC GAMBIT, you can assign any of your unassigned Blooded tokens to friendly BLOODED operatives. Each operative cannot have more than one of your Blooded tokens. Then, if four or more friendly operatives in the killzone have one of your Blooded tokens, you can select one of them to be under the GAZE OF THE GODS until the end of the turning point. ⏎ Whenever a friendly BLOODED operative has one of your Blooded tokens, its weapons have the Accurate 1 weapon rule. If that friendly BLOODED operative is under the GAZE OF THE GODS, you can retain one of your normal successes as a result of the Accurate 1 weapon rule as a critical success instead.
   - wahapedia.en＝You gain one Blooded token: ⏎ In the Ready step of each Strategy phase. ⏎ The first time an enemy operative is incapacitated during each turning point. ⏎ The first time a friendly operative is incapacitated within 6" of an enemy operative during each turning point. ⏎ As a STRATEGIC GAMBIT, you can assign any of your unassigned Blooded tokens to friendly BLOODED operatives. Each operative cannot have more than one of your Blooded tokens. Then, if four or more friendly operatives in the killzone have one of your Blooded tokens, you can select one of them to be under the GAZE OF THE GODS until the end of the turning point. ⏎ Whenever a friendly BLOODED operative has one of your Blooded tokens, its weapons have the Accurate 1 weapon rule. If that friendly BLOODED operative is under the GAZE OF THE GODS, you can retain one of your normal successes as a result of the Accurate 1 weapon rule as a critical success instead.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### brood-brother（数值 0／规则 1／文本 2／条目 0）

#### 规则不一致（1 处）

1. [weapon_rules] `operatives[7].weapons[0]|rules`（Sniper rifle (concealed)）
   - site＝["Devastating 3", "Heavy", "Silent", "Conceal ed Position *"]
   - wahapedia＝["Devastating 3", "Heavy", "Silent", "Concealed Position*"]
   - 裁定：取 wahapedia；依据：官方原文（下载PDF_2026-10/exaction_online_rules_jun26.txt:196）武器规则名写作 “Concealed Position*”，脚注作 “*Concealed Position: …”，无内部空格；site 版 “Conceal ed Position *” 为解析断词错误。

#### 文本不一致（2 处）

1. [wording] `faction_rules[0]|text`（Crossfire）
   - site.en＝Combined with their advanced coordination skills, the professional training and high-grade weapons of Brood Brothers make them a deadly threat. With a sinister synchronicity born of the alien Broodmind that worms through their psyche, these soldiers are capable of a concentration of firepower or a harmonising of blows that is ferociously effective. ⏎ Whenever a friendly BROOD BROTHER operative is shooting against or fighting against an enemy operative, after resolving all of your attack dice, if that enemy operative isn’t incapacitated it gains one of your Crossfire tokens. ⏎ Whenever a friendly BROOD BROTHER operative is shooting against, fighting against or retaliating against an enemy operative that has any of your Crossfire tokens, you can remove any of those tokens. For each that you do, you can re-roll one of your attack dice.
   - wahapedia.en＝Whenever a friendly BROOD BROTHER operative is shooting against or fighting against an enemy operative, after resolving all of your attack dice, if that enemy operative isn’t incapacitated it gains one of your Crossfire tokens. ⏎ Whenever a friendly BROOD BROTHER operative is shooting against, fighting against or retaliating against an enemy operative that has any of your Crossfire tokens, you can remove any of those tokens. For each that you do, you can re-roll one of your attack dice.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `operatives[11].abilities[2]|text`（Elusive）
   - site.en＝This operative can perform mission actions while within control range of an enemy operative (taking precedence over those actions’ normal conditions). It can move through enemy operatives, move within control range of them, and during the Charge action can leave their control range (it must still end the move following all requirements for that move).
   - wahapedia.en＝This operative can perform mission actions while within control range of an enemy operative (this takes precedence over those actions’ normal conditions). It can move through enemy operatives, move within control range of them, and during the Charge action can leave their control range (it must still end the move following all requirements for that move).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### canoptek-circle（数值 0／规则 0／文本 4／条目 0）

#### 文本不一致（4 处）

1. [wording] `faction_rules[0]|text`（Obelisk Node Matrix）
   - site.en＝Obelisk nodes are concentrations of Necron technology, hubs of energy and data streams. Whether raised up from their sites of ancient burial, formed from restructured local matter or phased into place from a pocket dimension, these angular nodes can empower a Cryptek and their servants. Impelled into positions where they can connect in a matrix of power, they aid the Cryptek’s ambitions whilst hampering their foes. ⏎ As a STRATEGIC GAMBIT in the first turning point, place your three OBELISK NODE markers wholly within your territory. As a STRATEGIC GAMBIT in each turning point after the first, you can move each of your OBELISK NODE markers up to 3" horizontally. ⏎ Your OBELISK NODE markers control other markers within 1" of them that no enemy operatives contest (treat your OBELISK NODE markers as friendly operatives for this purpose). If more than one player would use their OBELISK NODE markers to control the same marker, no OBELISK NODE markers control it. ⏎ Whenever one of your OBELISK NODE markers is within 6" horizontally of another of your OBELISK NODE markers, those markers and the area between them create an OBELISK NODE MATRIX above and below (in other words, their height in the killzone is irrelevant). If all three of your OBELISK NODE markers fulfil this, it creates a larger combined OBELISK NODE MATRIX. ⏎ Whenever a friendly CANOPTEK CIRCLE operative is within your OBELISK NODE MATRIX: ⏎ - Weapons on its datacard have the Accurate 1 weapon rule. ⏎ - Add 1 to its APL stat (to a maximum of 3).
   - wahapedia.en＝As a STRATEGIC GAMBIT in the first turning point, place your three OBELISK NODE markers wholly within your territory. As a STRATEGIC GAMBIT in each turning point after the first, you can move each of your OBELISK NODE markers up to 3" horizontally. ⏎ Your OBELISK NODE markers control other markers within 1" of them that no enemy operatives contest (treat your OBELISK NODE markers as friendly operatives for this purpose). If more than one player would use their OBELISK NODE markers to control the same marker, no OBELISK NODE markers control it. ⏎ Whenever one of your OBELISK NODE markers is within 6" horizontally of another of your OBELISK NODE markers, those markers and the area between them create an OBELISK NODE MATRIX above and below (in other words, their height in the killzone is irrelevant). If all three of your OBELISK NODE markers fulfil this, it creates a larger combined OBELISK NODE MATRIX. ⏎ Whenever a friendly CANOPTEK CIRCLE operative is within your OBELISK NODE MATRIX: ⏎ Weapons on its datacard have the Accurate 1 weapon rule. ⏎ Add 1 to its APL stat (to a maximum of 3).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `operatives[0].abilities[3]|text`（MOLECULAR BREACH）
   - site.en＝$19
   - wahapedia.en＝SUPPORT. Select one friendly CANOPTEK CIRCLE operative visible to and within 6" of this operative. Alternatively, you can select one friendly CANOPTEK CIRCLE operative visible to this operative and within your OBELISK NODE MATRIX (SUPPORT doesn’t apply to this selection). The next time the selected operative performs an action in which it moves, don’t move it. Instead, remove it from the killzone and set it back up wholly within a distance equal to its Move stat (or 3" if it was a Dash) horizontally of its original location (in a killzone that uses the close quarters rules, e.g. Killzone: Tomb World, this distance can be measured over and through Wall terrain and the operative can be set up on the other side). Note that it gains no additional distance when performing the Charge action. It must be set up in a location it can be placed, and unless it’s the Charge action, it cannot be set up within control range of an enemy operative. This operative cannot perform this action while within control range of an enemy operative.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `operatives[3].abilities[1]|text`（Expendable Construct）
   - site.en＝This operative is ignored for your opponent’s kill / elimination op (when it’s incapacitated, and when determining your starting number of operatives). It’s also ignored for victory conditions and scoring VPs if either require operatives to ‘ escape ’, ‘survive’ or be incapacitated by enemy operatives (if it escapes/survives/is incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.).
   - wahapedia.en＝This operative is ignored for your opponent’s kill/elimination op (when it’s incapacitated, and when determining your starting number of operatives). It’s also ignored for victory conditions and scoring VPs if either require operatives to ‘escape’, ‘survive’ or be incapacitated by enemy operatives (if it escapes/survives/is incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `ploys.strategy[3]|text`（SOULDRAIN）
   - site.en＝Whenever an enemy operative is within your OBELISK NODE MATRIX, or whenever it’s fighting or retaliating against a friendly CANOPTEK CIRCLE operative that’s within your OBELISK NODE MATRIX, subtract 1 from both Dmg stats of that enemy operative’s melee weapons (to a minimum of 2) until the end of the activation / counteraction. Note this means if the enemy operative moves through your OBELISK NODE MATRIX, apply this change at the end of that move action until the end of the activation/counteraction.
   - wahapedia.en＝Whenever an enemy operative is within your OBELISK NODE MATRIX, or whenever it’s fighting or retaliating against a friendly CANOPTEK CIRCLE operative that’s within your OBELISK NODE MATRIX, subtract 1 from both Dmg stats of that enemy operative’s melee weapons (to a minimum of 2) until the end of the activation/counteraction. Note this means if the enemy operative moves through your OBELISK NODE MATRIX, apply this change at the end of that move action until the end of the activation/counteraction.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### celestian-insidiants（数值 0／规则 1／文本 3／条目 1）

#### 规则不一致（1 处）

1. [weapon_rules] `operatives[3].weapons[1]|rules`（Hand flamer (deluge)）
   - site＝["Saturate", "Seek Light", "Torrent 0\" 1"]
   - wahapedia＝["Saturate", "Seek Light", "Torrent 0\"*"]
   - 裁定：取 wahapedia；依据：官方原文（咒缚军团/原始抓取_2026-12-14/02_gw_raw.txt:24）同类写作 “Torrent 0”*”，脚注 “*Note that Torrent 0” means you cannot select secondary targets …”；官方强蛮人暴群（03_gw_kill_team_team_rules_nobz_mob_raw.txt:159）亦作 “Torrent 0”, Burn*”。佐证：site 本队数据里同名脚注被解析为一条 kind=note 能力，其正文同样是 “1 Note that Torrent 0” means you cannot select secondary targets …”（与官方 “*Note that…” 逐字同文），证明 “1” 即官方脚注星号之误读。

#### 文本不一致（3 处）

1. [wording] `faction_rules[0]|text`（Martyrdom）
   - site.en＝Vaunted veterans of the Orders Militant, Celestian Insidiants hunt witches with extreme prejudice. Those struck down in the course of their duties become martyrs, their deaths only serving to harden the resolve of their surviving sisters. ⏎ Whenever an INSPIRING friendly CELESTIAN INSIDIANT operative is incapacitated, before it’s removed from the killzone, select one other friendly CELESTIAN INSIDIANT operative that operative is visible to or within 6" of. ⏎ Then, that selected operative gains one BENEDICTION (incapacitated operatives cannot be selected for a BENEDICTION).
   - wahapedia.en＝Whenever an INSPIRING friendly CELESTIAN INSIDIANT operative is incapacitated, before it’s removed from the killzone, select one other friendly CELESTIAN INSIDIANT operative that operative is visible to or within 6" of. ⏎ Then, that selected operative gains one BENEDICTION (incapacitated operatives cannot be selected for a BENEDICTION).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[2]|text`（Weapons of the Witch Hunters）
   - site.en＝Celestian Insidiants bear all manner of esoteric weapons, armour and equipment intended to shield them from sorcery and impede the ability of their quarry to channel malefic power. ⏎ PSYCHIC ranged weapons cannot inflict damage on friendly CELESTIAN INSIDIANT operatives. For the effects of PSYCHIC actions, friendly CELESTIAN INSIDIANT operatives cannot be selected and are never treated as being within those actions’ required distances. Whenever an operative is within 3" of a friendly CELESTIAN INSIDIANT operative: ⏎ - That operative cannot perform PSYCHIC actions or use PSYCHIC additional rules. ⏎ - That operative cannot use PSYCHIC ranged weapons. ⏎ - PSYCHIC melee weapons have no weapon rules and cannot have Dmg stats higher than 3/4. ⏎ Some weapons in this team’s rules have the Anti- PSYKER weapon rule below. ⏎ * Anti-PSYKER: Whenever this weapon is being used against an operative that has the PSYKER keyword, it has the Lethal 5+ weapon rule.
   - wahapedia.en＝PSYCHIC ranged weapons cannot inflict damage on friendly CELESTIAN INSIDIANT operatives. For the effects of PSYCHIC actions, friendly CELESTIAN INSIDIANT operatives cannot be selected and are never treated as being within those actions’ required distances. Whenever an operative is within 3" of a friendly CELESTIAN INSIDIANT operative: ⏎ That operative cannot perform PSYCHIC actions or use PSYCHIC additional rules. ⏎ That operative cannot use PSYCHIC ranged weapons. ⏎ PSYCHIC melee weapons have no weapon rules and cannot have Dmg stats higher than 3/4. ⏎ Some weapons in this team’s rules have the Anti-PSYKER weapon rule below. ⏎ *Anti-PSYKER: Whenever this weapon is being used against an operative that has the PSYKER keyword, it has the Lethal 5+ weapon rule.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[3]|text`（Inspiration）
   - site.en＝Veteran Celestians of the Orders Militant lead by example, inspiring their sisters by throwing themselves into the heaviest fighting against the deadliest of enemies. ⏎ Whenever a friendly CELESTIAN INSIDIANT operative: ⏎ - Incapacitates an enemy operative that has a Wounds stat of 6 or more, that friendly operative becomes INSPIRING. ⏎ - Performs the Charge action, before it moves, it becomes INSPIRING. ⏎ Whenever a friendly CELESTIAN INSIDIANT operative is INSPIRING, weapons on its datacard have the Severe weapon rule.
   - wahapedia.en＝Whenever a friendly CELESTIAN INSIDIANT operative: ⏎ Incapacitates an enemy operative that has a Wounds stat of 6 or more, that friendly operative becomes INSPIRING. ⏎ Performs the Charge action, before it moves, it becomes INSPIRING. ⏎ Whenever a friendly CELESTIAN INSIDIANT operative is INSPIRING, weapons on its datacard have the Severe weapon rule.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。

#### 条目差异（1 处）

1. [missing_waha] `operatives[3].abilities[1]`
   - 仅 site 有：
   - 判定：wahapedia 缺该条目；合并以 site 为准。


### chaos-cult（数值 0／规则 0／文本 2／条目 0）

#### 文本不一致（2 处）

1. [wording] `faction_rules[0]|text`（Accursed Gifts）
   - site.en＝Accursed followers of Chaos are blessed by the gods with a horrifying array of mutations. Chiropteran wings, rigid horns, wicked claws and dextrous tentacles: all of these diabolical gifts are used to devastating effect. ⏎ ACCURSED GIFTS are rules that friendly CHAOS CULT operatives gain when they turn into another operative type (see Mutation faction rule). The first time a friendly DEVOTEE operative turns into a MUTANT operative during the battle, select your primary ACCURSED GIFT. The first time a friendly MUTANT operative turns into a TORMENT operative during the battle, select your secondary ACCURSED GIFT. ⏎ All friendly MUTANT operatives have your primary ACCURSED GIFT, and all friendly TORMENT operatives have your primary and secondary ACCURSED GIFTS. You cannot select the same ACCURSED GIFT more than once per battle. ⏎ 1. Deformed Wings Tattered, leathery wings burst from heaving folds of flesh. These infernal mutations allow their wretched bearer to ascend and drop into the fray with terrifying agility. Whenever this operative is climbing up, you can treat the vertical distance as 2" (regardless of how far the operative actually moves vertically). Whenever this operative is dropping, ignore the vertical distance. ⏎ 2. Fleet Muscular, misshapen limbs, undulating tentacles and slime-slick extrusions propel mutant Cultists across the battlefield with a speed that is as shocking as it is horrific. Add 1" to this operative’s Move stat. ⏎ 3. Chitinous Hardened plates formed of chitinous, daemonic material erupt from angry, swollen flesh, lending the accursed unholy resilience and turning lasbolts, bullets and blades aside. Improve this operative’s Save stat by 1. ⏎ 4. Horned Pairs of sharp, curved horns protrude from the foreheads of some mutant Cultists, used to charge, gore and impale their victims. Whenever this operative ends its move during the Charge action, you can inflict 1 damage on one enemy operative within its control range, or D3 damage instead if this operative is a TORMENT. ⏎ 5. Sinewed Within this Cultist’s twisted form, hardened sinews and tendons bind muscle, lending monstrous strength to each and every strike they make. You can ignore any changes to the Hit stat of this operative’s melee weapons from being injured. This operative’s melee weapons have the Brutal weapon rule. ⏎ 6. Barbed This Cultist’s body and weapons are coated with sharp barbs that bite into those nearby, ripping flesh and spilling blood. Whenever this operative is fighting or retaliating: Enemy operatives cannot assist. The first time you strike during that sequence, also inflict 1 damage on each other enemy operative within this operative’s control range, or D3 damage instead if this operative is a TORMENT (roll separately for each).
   - wahapedia.en＝ACCURSED GIFTS are rules that friendly CHAOS CULT operatives gain when they turn into another operative type (see Mutation faction rule). The first time a friendly DEVOTEE operative turns into a MUTANT operative during the battle, select your primary ACCURSED GIFT. The first time a friendly MUTANT operative turns into a TORMENT operative during the battle, select your secondary ACCURSED GIFT. ⏎ All friendly MUTANT operatives have your primary ACCURSED GIFT, and all friendly TORMENT operatives have your primary and secondary ACCURSED GIFTS. You cannot select the same ACCURSED GIFT more than once per battle. ⏎ 1. Deformed Wings ⏎ Tattered, leathery wings burst from heaving folds of flesh. These infernal mutations allow their wretched bearer to ascend and drop into the fray with terrifying agility. ⏎ Whenever this operative is climbing up, you can treat the vertical distance as 2" (regardless of how far the operative actually moves vertically). Whenever this operative is dropping, ignore the vertical distance. ⏎ 2. Fleet ⏎ Muscular, misshapen limbs, undulating tentacles and slime-slick extrusions propel mutant Cultists across the battlefield with a speed that is as shocking as it is horrific. ⏎ Add 1" to this operative’s Move stat. ⏎ 3. Chitinous ⏎ Hardened plates formed of chitinous, daemonic material erupt from angry, swollen flesh, lending the accursed unholy resilience and turning lasbolts, bullets and blades aside. ⏎ Improve this operative’s Save stat by 1. ⏎ 4. Horned ⏎ Pairs of sharp, curved horns protrude from the foreheads of some mutant Cultists, used to charge, gore and impale their victims. ⏎ Whenever this operative ends its move during the Charge action, you can inflict 1 damage on one enemy operative within its control range, or D3 damage instead if this operative is a TORMENT. ⏎ 5. Sinewed ⏎ Within this Cultist’s twisted form, hardened sinews and tendons bind muscle, lending monstrous strength to each and every strike they make. ⏎ You can ignore any changes to the Hit stat of this operative’s melee weapons from being injured. This operative’s melee weapons have the Brutal weapon rule. ⏎ 6. Barbed ⏎ This Cultist’s body and weapons are coated with sharp barbs that bite into those nearby, ripping flesh and spilling blood. ⏎ Whenever this operative is fighting or retaliating: ⏎ Enemy operatives cannot assist. ⏎ The first time you strike during that sequence, also inflict 1 damage on each other enemy operative within this operative’s control range, or D3 damage instead if this operative is a TORMENT (roll separately for each).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（Mutation）
   - site.en＝Through arcane ritual, the most devoted among a Chaos Cult have profane symbols carved into their flesh or tattooed onto their skin. Should the correct words of invocation be uttered, these icons appear to draw empyric power, mutating the form of the devotee. This doesn’t satisfy the dark cravings and power lust of some; depraved prayers are written upon flayed skin and nailed into tormented flesh, and daemons are summoned and bound into mortal bodies. ⏎ During the battle, friendly CHAOS CULT operatives can MUTATE as follows: ⏎ - As a STRATEGIC GAMBIT, you can MUTATE a number of friendly CHAOS CULT operatives based on the turning point as follows: TP1 = 2, TP2 = 2, TP3 = 3, TP4+ = 4. ⏎ - Whenever a friendly DEVOTEE operative incapacitates an enemy operative within its control range, it can MUTATE. ⏎ - Each operative cannot MUTATE more than once per turning point. ⏎ Whenever a friendly operative MUTATES, select one of the following: ⏎ - If it’s a DEVOTEE operative, turn it into a MUTANT operative. ⏎ - If it’s a MUTANT operative, turn it into a TORMENT operative (max twice per turning point). ⏎ - It can regain up to D3+1 lost wounds. ⏎ You cannot have more than five MUTANT operatives and three TORMENT operatives at once. Whenever a friendly operative turns into a new operative: ⏎ - Swap the miniatures, ensuring the centre of the new miniature’s base is as close as possible to where the centre of the old miniature’s base was. This can put it within control range of enemy operatives, and if the old miniature was, the new miniature must be if possible. ⏎ - The new operative type loses a number of wounds equal to the lost wounds of its preceding operative type. ⏎ - It’s still the same operative for any rules it’s already been selected for. The operative is simply a new operative type and will use that new type’s miniature and datacard rules.
   - wahapedia.en＝During the battle, friendly CHAOS CULT operatives can MUTATE as follows: ⏎ As a STRATEGIC GAMBIT, you can MUTATE a number of friendly CHAOS CULT operatives based on the turning point as follows: TP1 = 2, TP2 = 2, TP3 = 3, TP4+ = 4. ⏎ Whenever a friendly DEVOTEE operative incapacitates an enemy operative within its control range, it can MUTATE. ⏎ Each operative cannot MUTATE more than once per turning point. ⏎ Whenever a friendly operative MUTATES, select one of the following: ⏎ If it’s a DEVOTEE operative, turn it into a MUTANT operative. ⏎ If it’s a MUTANT operative, turn it into a TORMENT operative (max twice per turning point). ⏎ It can regain up to D3+1 lost wounds. ⏎ You cannot have more than five MUTANT operatives and three TORMENT operatives at once. Whenever a friendly operative turns into a new operative: ⏎ Swap the miniatures, ensuring the centre of the new miniature’s base is as close as possible to where the centre of the old miniature’s base was. This can put it within control range of enemy operatives, and if the old miniature was, the new miniature must be if possible. ⏎ The new operative type loses a number of wounds equal to the lost wounds of its preceding operative type. ⏎ It’s still the same operative for any rules it’s already been selected for. The operative is simply a new operative type and will use that new type’s miniature and datacard rules.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### corsair-voidscarred（数值 0／规则 0／文本 3／条目 0）

#### 文本不一致（3 处）

1. [wording] `faction_rules[0]|text`（Rifles）
   - site.en＝Whilst not all Aeldari outcasts have walked the Path of the Warrior, all are skilled in the use of rifles. ⏎ Whenever a friendly CORSAIR VOIDSCARRED operative is shooting with a shuriken rifle or ranger long rifle during an activation in which it hasn’t performed the Charge, Fall Back or Reposition action, that weapon has the Accurate 1 weapon rule. Note that operative isn’t restricted from performing those actions after shooting.
   - wahapedia.en＝Whenever a friendly CORSAIR VOIDSCARRED operative is shooting with a shuriken rifle or ranger long rifle during an activation in which it hasn’t performed the Charge, Fall Back or Reposition action, that weapon has the Accurate 1 weapon rule. Note that operative isn’t restricted from performing those actions after shooting.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（Aeldari Raiders）
   - site.en＝Aeldari are lithe, graceful and swift – qualities the Corsair Voidscarred utilise to outmanoeuvre their enemies. ⏎ Each friendly CORSAIR VOIDSCARRED operative can perform a free Dash action during their activation.
   - wahapedia.en＝Each friendly CORSAIR VOIDSCARRED operative can perform a free Dash action during their activation.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `ploys.firefight[0]|text`（OPPORTUNISTIC FIGHTERS）
   - site.en＝Use this fire fight ploy when an enemy operative performs the Fall Back action. Before it moves, inflict 2D3 damage on that operative for each friendly CORSAIR VOIDSCARRED operative within its control range.
   - wahapedia.en＝Use this firefight ploy when an enemy operative performs the Fall Back action. Before it moves, inflict 2D3 damage on that operative for each friendly CORSAIR VOIDSCARRED operative within its control range.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### death-korps（数值 0／规则 0／文本 1／条目 2）

#### 文本不一致（1 处）

1. [wording] `faction_rules[0]|text`（Guardsmen Orders）
   - site.en＝The soldiers of the Death Korps of Krieg are unquestioningly loyal to their officers, following barked orders with a speed and efficiency that is the envy of many other regiments. ⏎ STRATEGIC GAMBIT and SUPPORT. A friendly DEATH KORPS WATCHMASTER operative can issue a GUARDSMAN ORDER. Whenever it does, select one GUARDSMAN ORDER for all friendly DEATH KORPS operatives within 6" of it to receive. ⏎ Whenever a friendly operative receives a GUARDSMAN ORDER, apply its rules until the end of the turning point. Operatives cannot benefit from more than one GUARDSMAN ORDER at once; they only benefit from the most recent order they received during the turning point. ⏎ Take Aim! Outfitted and trained for attritional infantry combat, the soldiers of Krieg have undertaken endless hours of lasgun drills. Ranged weapons of operatives that received this order (excluding mortar barrage and remote detonator) have the Ceaseless weapon rule. ⏎ Fix Bayonets! The kind of warfare undertaken by the Death Korps of Krieg requires their troopers to be well versed in close-quarters fighting and trench clearance. Melee weapons of operatives that received this order have the Ceaseless weapon rule. ⏎ Dig In! Obstinate to the last, the soldiers of Krieg establish defensive positions and hold them with grim determination. Whenever an operative is shooting a friendly operative that’s received this order, if you can retain any cover saves, you can re-roll any of your defence dice results of one result (e.g. results of 2). ⏎ Move! Move! Move! Responding to a barked order from their Watchmaster, the soldiers of Krieg pick up the pace and hustle towards their next objective. Whenever an operative that’s received this order is performing the Reposition action, add 1" to its Move stat.
   - wahapedia.en＝STRATEGIC GAMBIT and SUPPORT. A friendly DEATH KORPS WATCHMASTER operative can issue a GUARDSMAN ORDER. Whenever it does, select one GUARDSMAN ORDER for all friendly DEATH KORPS operatives within 6" of it to receive. ⏎ Whenever a friendly operative receives a GUARDSMAN ORDER, apply its rules until the end of the turning point. Operatives cannot benefit from more than one GUARDSMAN ORDER at once; they only benefit from the most recent order they received during the turning point. ⏎ Take Aim! ⏎ Outfitted and trained for attritional infantry combat, the soldiers of Krieg have undertaken endless hours of lasgun drills. ⏎ Ranged weapons of operatives that received this order (excluding mortar barrage and remote detonator) have the Ceaseless weapon rule. ⏎ Fix Bayonets! ⏎ The kind of warfare undertaken by the Death Korps of Krieg requires their troopers to be well versed in close-quarters fighting and trench clearance. ⏎ Melee weapons of operatives that received this order have the Ceaseless weapon rule. ⏎ Dig In! ⏎ Obstinate to the last, the soldiers of Krieg establish defensive positions and hold them with grim determination. ⏎ Whenever an operative is shooting a friendly operative that’s received this order, if you can retain any cover saves, you can re-roll any of your defence dice results of one result (e.g. results of 2). ⏎ Move! Move! Move! ⏎ Responding to a barked order from their Watchmaster, the soldiers of Krieg pick up the pace and hustle towards their next objective. ⏎ Whenever an operative that’s received this order is performing the Reposition action, add 1" to its Move stat.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。

#### 条目差异（2 处）

1. [missing_site] `operatives[10].abilities[waha:0]`（Relay Orders）
   - 仅 wahapedia 有：Relay Orders
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
2. [missing_waha] `operatives[10].abilities[0]`（SIGNAL）
   - 仅 site 有：SIGNAL
   - 判定：wahapedia 缺该条目；合并以 site 为准。


### deathwatch（数值 0／规则 0／文本 7／条目 0）

#### 文本不一致（7 处）

1. [wording] `faction_rules[0]|text`（Veteran Astartes）
   - site.en＝These genetically modified superhumans are made to wage unending war. Their skills have been honed over long years of battle and further refined with specialist knowledge through their Long Vigil. ⏎ During each friendly DEATHWATCH operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions and an auxiliary grenade launcher, frag cannon, heavy plasma incinerator, infernus heavy bolter, plasma pistol or stalker bolt rifle is selected for both, or if a melta bomb is selected for either, 1 additional AP must be spent for the second action. ⏎ Each friendly DEATHWATCH operative can counteract regardless of its order. Whenever it does, it can perform an additional 1AP action for free during that counteraction, but both actions must be different and you cannot perform a Fight and Shoot action during the same counteraction.
   - wahapedia.en＝During each friendly DEATHWATCH operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions and an auxiliary grenade launcher, frag cannon, heavy plasma incinerator, infernus heavy bolter, plasma pistol or stalker bolt rifle is selected for both, or if a melta bomb is selected for either, 1 additional AP must be spent for the second action. ⏎ Each friendly DEATHWATCH operative can counteract regardless of its order. Whenever it does, it can perform an additional 1AP action for free during that counteraction, but both actions must be different and you cannot perform a Fight and Shoot action during the same counteraction.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（Special Issue Ammunition）
   - site.en＝The Deathwatch utilise a range of specialised ammunition in many of their weapons. Each type is designed to eliminate specific xenos foes. ⏎ Once per turning point, when a friendly DEATHWATCH operative is performing the Shoot action, in the Select Weapon step, you can use this rule. If you do, select one of the following weapon rules for that operative’s ranged weapons to have until the end of the action. This rule cannot be used with explosive grenades (see universal equipment) or melta bombs. ⏎ - Blast 1" (you cannot select this if the weapon profile being used has the Torrent weapon rule) ⏎ - Devastating 1 ⏎ - Lethal 5+ ⏎ - Piercing Crits 1 ⏎ - Saturate ⏎ - Severe
   - wahapedia.en＝Once per turning point, when a friendly DEATHWATCH operative is performing the Shoot action, in the Select Weapon step, you can use this rule. If you do, select one of the following weapon rules for that operative’s ranged weapons to have until the end of the action. This rule cannot be used with explosive grenades (see universal equipment) or melta bombs. ⏎ Blast 1" (you cannot select this if the weapon profile being used has the Torrent weapon rule) ⏎ Devastating 1 ⏎ Lethal 5+ ⏎ Piercing Crits 1 ⏎ Saturate ⏎ Severe
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `operatives[5].abilities[0]|text`（Brutal Assault）
   - site.en＝Whenever this operative is fighting, its heavy thunder hammer has the Brutal weapon rule. Whenever this operative performs the Charge action, its heavy thunder hammer has the Ceaseless weapon rule until the end of the activation / counteraction.
   - wahapedia.en＝Whenever this operative is fighting, its heavy thunder hammer has the Brutal weapon rule. Whenever this operative performs the Charge action, its heavy thunder hammer has the Ceaseless weapon rule until the end of the activation/counteraction.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `operatives[6].abilities[1]|text`（Auspex Triangulation）
   - site.en＝The Advanced Auspex Scan firefight ploy costs you 0CP when both of the following are true: This operative isn’t within control range of enemy operatives. The target of that Shoot action (primary target, if relevant) is visible to this operative. Note that it doesn’t have to be this operative performing the Shoot action, and that any subsequent Shoot actions during that activation / counteraction must meet these same requirements (or that ploy has no effect on those subsequent Shoot actions).
   - wahapedia.en＝The Advanced Auspex Scan firefight ploy costs you 0CP when both of the following are true: This operative isn’t within control range of enemy operatives. The target of that Shoot action (primary target, if relevant) is visible to this operative. Note that it doesn’t have to be this operative performing the Shoot action, and that any subsequent Shoot actions during that activation/counteraction must meet these same requirements (or that ploy has no effect on those subsequent Shoot actions).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
5. [wording] `operatives[8].abilities[1]|text`（Clandestine Headtaker）
   - site.en＝This operative can perform the Charge action while it has a Conceal order. Whenever this operative is fighting against an operative it wasn’t visible to at the start of the activation / counteraction, the first time you strike during that sequence, you can immediately resolve another of your successes as a strike (before your opponent).
   - wahapedia.en＝This operative can perform the Charge action while it has a Conceal order. Whenever this operative is fighting against an operative it wasn’t visible to at the start of the activation/counteraction, the first time you strike during that sequence, you can immediately resolve another of your successes as a strike (before your opponent).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
6. [wording] `ploys.firefight[0]|text`（SUFFER NOT THE ALIEN）
   - site.en＝Use this firefight ploy after rolling your attack dice for a friendly DEATHWATCH operative, if it’s shooting against, fighting against, or retaliating against an operative that doesn’t have the IMPERIUM keyword. Until the end of that sequence, that friendly operative’s weapons have the Ceaseless weapon rule, or Relentless instead if the enemy operative also doesn’t have the CHAOS keyword.
   - wahapedia.en＝Use this firefight ploy after rolling your attack dice for a friendly DEATHWATCH operative, if it’s shooting against, fighting against, or retaliating against an operative that doesn’t have the IMPERIUM keyword. That friendly operative’s weapons have the Ceaseless weapon rule until the end of that sequence; if that enemy operative also doesn’t have the CHAOS keyword, that friendly operative’s weapons have the Relentless weapon rule until the end of that sequence instead.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
7. [wording] `ploys.firefight[1]|text`（ADVANCED AUSPEX SCAN）
   - site.en＝Use this firefight ploy when a friendly DEATHWATCH operative performs the Shoot action. Until the end of the activation / counteraction, its ranged weapons have the Saturate weapon rule and enemy operatives cannot be obscured.
   - wahapedia.en＝Use this firefight ploy when a friendly DEATHWATCH operative performs the Shoot action. Until the end of the activation/counteraction, its ranged weapons have the Saturate weapon rule and enemy operatives cannot be obscured.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### elucidian-starstrider（数值 0／规则 0／文本 3／条目 0）

#### 文本不一致（3 处）

1. [wording] `faction_rules[0]|text`（Warrant of Trade）
   - site.en＝The writ of a Rogue Trader allows them incredible access across the Imperium. With more flexibility than almost any other agents of the Imperium, they bar ter, intimidate and ’borrow’ to gain valuable resources that allow them to enter any engagement with the upper hand. ⏎ Up to four times per battle, you can use a WARRANT OF TRADE rule (below). Each one specifies when it can be used, and you cannot use the same WARRANT OF TRADE rule more than once per battle.
   - wahapedia.en＝Up to four times per battle, you can use a WARRANT OF TRADE rule (below). Each one specifies when it can be used, and you cannot use the same WARRANT OF TRADE rule more than once per battle.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[3]|text`（Coerce）
   - site.en＝When: At the start of the Set Up Operatives step. ⏎ Effect: Your opponent must set up all of their operatives before you set up any. Additionally, select one of the following options: ⏎ - Your opponent must set up all of their equipment before you set up any. ⏎ - You can set up all of your equipment before your opponent sets up any.
   - wahapedia.en＝When: At the start of the Set Up Operatives step. ⏎ Effect: Your opponent must set up all of their operatives before you set up any. Additionally, select one of the following options: ⏎ Your opponent must set up all of their equipment before you set up any. ⏎ You can set up all of your equipment before your opponent sets up any.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[8]|text`（Privateer Support Assets）
   - site.en＝The Starstriders never stray too far from the New Dawn. Overhead, its massive batteries of ship-based artillery rain down on enemies, providing invaluable air support. ⏎ Once per Firefight phase, when a friendly ELUCIDIAN STARSTRIDER NAVIS or ELUCIDIAN STARSTRIDER ELUCIA VHANE operative performs the Shoot action, you can select one of the following PRIVATEER SUPPORT ASSET ranged weapons for it to use. You cannot use each PRIVATEER SUPPORT ASSET more than once per battle. ⏎ Whenever a friendly ELUCIDIAN STARSTRIDER operative is using a PRIVATEER SUPPORT ASSET, determine cover saves differently. Instead, the target has a cover save if any part of its base is underneath Vantage terrain. Note that while this can affect the target’s cover save, you must still select a valid target as normal. In other words, the shot is guided by an operative in the killzone, but it comes from above. ⏎ Archeotech beam ⏎ NAME ATK HIT DMG ⏎ Archeotech beam 4 3+ 6/7 ⏎ WR ⏎ Heavy (Reposition only), Piercing 2, Silent ⏎ Plasma battery ⏎ NAME ATK HIT DMG ⏎ Plasma battery 5 4+ 5/6 ⏎ WR ⏎ Heavy (Reposition only), Lethal 5+, Piercing 1, Silent ⏎ Macrocannon ⏎ NAME ATK HIT DMG ⏎ Macrocannon 5 4+ 4/5 ⏎ WR ⏎ Heavy (Reposition only), Piercing Crits 1, Saturate, Silent, Torrent 2" ⏎ Guided shell ⏎ NAME ATK HIT DMG ⏎ Guided shell 5 4+ 3/4 ⏎ WR ⏎ Blast 2", Heavy (Reposition only), Silent ⏎ Cluster bomb ⏎ NAME ATK HIT DMG ⏎ Cluster bomb 5 4+ 2/3 ⏎ WR ⏎ Blast 3", Heavy (Reposition only), Silent
   - wahapedia.en＝Once per Firefight phase, when a friendly ELUCIDIAN STARSTRIDER NAVIS or ELUCIDIAN STARSTRIDER ELUCIA VHANE operative performs the Shoot action, you can select one of the following PRIVATEER SUPPORT ASSET ranged weapons for it to use. You cannot use each PRIVATEER SUPPORT ASSET more than once per battle. ⏎ Whenever a friendly ELUCIDIAN STARSTRIDER operative is using a PRIVATEER SUPPORT ASSET, determine cover saves differently. Instead, the target has a cover save if any part of its base is underneath Vantage terrain. Note that while this can affect the target’s cover save, you must still select a valid target as normal. In other words, the shot is guided by an operative in the killzone, but it comes from above. ⏎ Archeotech beam ⏎ NAME ⏎ ATK ⏎ HIT ⏎ DMG ⏎ Archeotech beam ⏎ 4 ⏎ 3+ ⏎ 6/7 ⏎ WR ⏎ Heavy (Reposition only), Piercing 2, Silent ⏎ Plasma battery ⏎ NAME ⏎ ATK ⏎ HIT ⏎ DMG ⏎ Plasma battery ⏎ 5 ⏎ 4+ ⏎ 5/6 ⏎ WR ⏎ Heavy (Reposition only), Lethal 5+, Piercing 1, Silent ⏎ Macrocannon ⏎ NAME ⏎ ATK ⏎ HIT ⏎ DMG ⏎ Macrocannon ⏎ 5 ⏎ 4+ ⏎ 4/5 ⏎ WR ⏎ Heavy (Reposition only), Piercing Crits 1, Saturate, Silent, Torrent 2" ⏎ Guided shell ⏎ NAME ⏎ ATK ⏎ HIT ⏎ DMG ⏎ Guided shell ⏎ 5 ⏎ 4+ ⏎ 3/4 ⏎ WR ⏎ Blast 2", Heavy (Reposition only), Silent ⏎ Cluster bomb ⏎ NAME ⏎ ATK ⏎ HIT ⏎ DMG ⏎ Cluster bomb ⏎ 5 ⏎ 4+ ⏎ 2/3 ⏎ WR ⏎ Blast 3", Heavy (Reposition only), Silent
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### exaction-squad（数值 0／规则 0／文本 4／条目 2）

#### 文本不一致（4 处）

1. [wording] `equipment.faction[1]|text`（MANACLES）
   - site.en＝Whenever an enemy operative would perform the Fall Back action while within control range of a friendly EXACTION SQUAD operative, if no other enemy operatives are within that friendly operative’s control range, you can use this rule. If you do, roll two D6, or one D6 if that enemy operative has a higher Wounds stat than that friendly operative. If any result is a 4+, that enemy operative cannot perform that action during that activation / counteraction (no AP are spent on it), and you cannot use this rule again during this turning point..
   - wahapedia.en＝Whenever an enemy operative would perform the Fall Back action while within control range of a friendly EXACTION SQUAD operative, if no other enemy operatives are within that friendly operative’s control range, you can use this rule. If you do, roll two D6, or one D6 if that enemy operative has a higher Wounds stat than that friendly operative. If any result is a 4+, that enemy operative cannot perform that action during that activation/counteraction (no AP are spent on it), and you cannot use this rule again during this turning point..
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[0]|text`（Ruthless Efficiency）
   - site.en＝A target, whether marked to be apprehended or eliminated, stands little chance of escaping the attention of an Adeptus Arbites Exaction Squad. ⏎ Whenever a friendly EXACTION SQUAD operative is shooting (excluding with frag or krak grenades) and you’re selecting a valid target, you can use this rule. If you do, having other friendly EXACTION SQUAD operatives within an enemy operative’s control range doesn’t prevent that enemy operative from being selected.
   - wahapedia.en＝Whenever a friendly EXACTION SQUAD operative is shooting (excluding with frag or krak grenades) and you’re selecting a valid target, you can use this rule. If you do, having other friendly EXACTION SQUAD operatives within an enemy operative’s control range doesn’t prevent that enemy operative from being selected.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[1]|text`（Marked for Justice）
   - site.en＝Exaction Squads prioritise their targets, focusing their ire on those marked for immediate punishment before moving on to the next transgressor. ⏎ STRATEGIC GAMBIT. Select one enemy operative to be your mark for the turning point. Whenever a friendly EXACTION SQUAD operative is shooting against, fighting against or retaliating against your mark, that friendly operative’s weapons have the Punishing weapon rule. Whenever your mark is incapacitated, you can select a new enemy operative to be your mark for the turning point (and can continue to do so during this turning point).
   - wahapedia.en＝STRATEGIC GAMBIT. Select one enemy operative to be your mark for the turning point. Whenever a friendly EXACTION SQUAD operative is shooting against, fighting against or retaliating against your mark, that friendly operative’s weapons have the Punishing weapon rule. Whenever your mark is incapacitated, you can select a new enemy operative to be your mark for the turning point (and can continue to do so during this turning point).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `faction_rules[2]|text`（Repress）
   - site.en＝Experienced in suppressing riots, rebellions and various other kinds of unrest, the Adeptus Arbites are resilient in the face of any oncoming foe, no matter their origin. ⏎ Some weapons in this team’s rules have the Repress weapon rule below. ⏎ * Repress: Whenever this operative is using this weapon: ⏎ - Each of your blocks can be allocated to block two unresolved successes (instead of one). ⏎ - If this operative is retaliating, you resolve the first attack dice (i.e. defender instead of attacker).
   - wahapedia.en＝Some weapons in this team’s rules have the Repress weapon rule below. ⏎ *Repress: Whenever this operative is using this weapon: ⏎ Each of your blocks can be allocated to block two unresolved successes (instead of one). ⏎ If this operative is retaliating, you resolve the first attack dice (i.e. defender instead of attacker).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。

#### 条目差异（2 处）

1. [missing_site] `operatives[0].abilities[waha:1]`（Nuncio-aquila）
   - 仅 wahapedia 有：Nuncio-aquila
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
2. [missing_waha] `operatives[0].abilities[1]`（DEPLOY NUNCIO-AQUILA）
   - 仅 site 有：DEPLOY NUNCIO-AQUILA
   - 判定：wahapedia 缺该条目；合并以 site 为准。


### exodite-dragon-masters（数值 0／规则 0／文本 4／条目 15）

- 说明：wahapedia 无 ploys.strategic_asset 类别（site 15 条），该类未跨源比对

#### 文本不一致（4 处）

1. [wording] `faction_rules[0]|text`（Drakesteed Agility）
   - site.en＝Dragon Masters guide their drakesteeds in rushing charges or banking turns to home in on their prey. ⏎ EXODITE DRAGON MASTER MOUNTED operatives cannot perform the Charge, Dash, Fall Back or Reposition actions; instead they can perform the Sprint and Turn unique actions.
   - wahapedia.en＝EXODITE DRAGON MASTER MOUNTED operatives cannot perform the Charge, Dash, Fall Back or Reposition actions; instead they can perform the Sprint and Turn unique actions.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[3]|text`（Draconic Cavalry Tactics）
   - site.en＝Dragon Master triads send forth their Drakolithes to flush out the prey before surging from ambush. The riders’ drakesteeds possess acute hunting instincts, while from their elevated positions the Exodites can strike down prey who seek to stay out of reach. ⏎ When setting up an EXODITE DRAGON MASTER kill team before the battle, the first third of your kill team must be friendly DRAKOLITHE operatives set up as normal. Each friendly EXODITE DRAGON MASTER MOUNTED operative thereafter must be set up in reserve: place it to one side instead of in the killzone. ⏎ In the first Firefight phase, each friendly EXODITE DRAGON MASTER MOUNTED operative set up in reserve is activated as normal. When it is, set it up in a location it can be placed on the killzone floor with its base touching your killzone edge (it’s no longer in reserve). The operative is treated as performing the Turn action (spend the AP accordingly), then continue its activation as normal. ⏎ Each friendly EXODITE DRAGON MASTER MOUNTED operative is activated twice per turning point (it’s only expended after the second activation). You cannot spend more than 3AP for it per activation, or more than its APL stat per turning point. ⏎ Each friendly EXODITE DRAGON MASTER MOUNTED operative cannot be in cover from or obscured by Light terrain, terrain parts less than 2" tall or terrain that’s not wholly intervening. Whenever a friendly EXODITE DRAGON MASTER MOUNTED operative would perform the Fight action, the distance requirements of its control range can be changed to 1" horizontally and 4" vertically until the end of that action.
   - wahapedia.en＝When setting up an EXODITE DRAGON MASTER kill team before the battle, the first third of your kill team must be friendly DRAKOLITHE operatives set up as normal. Each friendly EXODITE DRAGON MASTER MOUNTED operative thereafter must be set up in reserve: place it to one side instead of in the killzone. ⏎ In the first Firefight phase, each friendly EXODITE DRAGON MASTER MOUNTED operative set up in reserve is activated as normal. When it is, set it up in a location it can be placed on the killzone floor with its base touching your killzone edge (it’s no longer in reserve). The operative is treated as performing the Turn action (spend the AP accordingly), then continue its activation as normal. ⏎ Each friendly EXODITE DRAGON MASTER MOUNTED operative is activated twice per turning point (it’s only expended after the second activation). You cannot spend more than 3AP for it per activation, or more than its APL stat per turning point. ⏎ Each friendly EXODITE DRAGON MASTER MOUNTED operative cannot be in cover from or obscured by Light terrain, terrain parts less than 2" tall or terrain that’s not wholly intervening. Whenever a friendly EXODITE DRAGON MASTER MOUNTED operative would perform the Fight action, the distance requirements of its control range can be changed to 1" horizontally and 4" vertically until the end of that action.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[4]|text`（Mercurial Speed）
   - site.en＝Controlled breeding and harsh environments have granted drakesteeds powerful muscles. At their master’s command, they can switch from poised stillness to breakneck lunges too fast for the eye to follow. ⏎ Each friendly EXODITE DRAGON MASTER operative has a SPEED that has three levels: SPEED 3-, SPEED 4+ and SPEED 7+. An operative can only have one SPEED level at a time, and it starts the battle with SPEED 3-. ⏎ An EXODITE DRAGON MASTER MOUNTED operative has SPEED 3- if either of the following are true: ⏎ - It ends the Sprint action and it either moved backwards or less than 4" forwards. ⏎ - It ends its activation without performing the Sprint action. ⏎ An EXODITE DRAGON MASTER MOUNTED operative has SPEED 4+ if it ends the Sprint action and moved 4" or more during that action, or SPEED 7+ instead if it moved 7" or more during that action. ⏎ Whenever an operative is shooting a friendly EXODITE DRAGON MASTER operative, if that friendly operative has SPEED 4+, you can retain one of your defence dice as a normal success without rolling it; if it has SPEED 7+, you can retain one as a critical success instead. ⏎ EXODITE DRAGON MASTER DRAKOLITHE operatives’ SPEED changes as described on their datacard.
   - wahapedia.en＝Each friendly EXODITE DRAGON MASTER operative has a SPEED that has three levels: SPEED 3-, SPEED 4+ and SPEED 7+. An operative can only have one SPEED level at a time, and it starts the battle with SPEED 3-. ⏎ An EXODITE DRAGON MASTER MOUNTED operative has SPEED 3- if either of the following are true: ⏎ It ends the Sprint action and it either moved backwards or less than 4" forwards. ⏎ It ends its activation without performing the Sprint action. ⏎ An EXODITE DRAGON MASTER MOUNTED operative has SPEED 4+ if it ends the Sprint action and moved 4" or more during that action, or SPEED 7+ instead if it moved 7" or more during that action. ⏎ Whenever an operative is shooting a friendly EXODITE DRAGON MASTER operative, if that friendly operative has SPEED 4+, you can retain one of your defence dice as a normal success without rolling it; if it has SPEED 7+, you can retain one as a critical success instead. ⏎ EXODITE DRAGON MASTER DRAKOLITHE operatives’ SPEED changes as described on their datacard.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `ploys.firefight[1]|text`（LEAP）
   - site.en＝Use this firefight ploy when a friendly EXODITE DRAGON MASTER MOUNTED operative performs the Sprint action. Instead of moving that operative, remove it from the killzone and set it back up in a location it can be placed within 1" horizontally of its original location. This distance cannot be measured through terrain feature s more than 2" tall, and that operative cannot be set up on Vantage terrain higher than 2" from the killzone floor. That operative is treated as having moved 4" for the purposes of its movement allowance and has SPEED 3-.
   - wahapedia.en＝Use this firefight ploy when a friendly EXODITE DRAGON MASTER MOUNTED operative performs the Sprint action. Instead of moving that operative, remove it from the killzone and set it back up in a location it can be placed within 1" horizontally of its original location. This distance cannot be measured through terrain features more than 2" tall, and that operative cannot be set up on Vantage terrain higher than 2" from the killzone floor. That operative is treated as having moved 4" for the purposes of its movement allowance and has SPEED 3-.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。

#### 条目差异（15 处）

1. [missing_waha] `ploys.strategic_asset[0]`（MOONSONG CULL）
   - 仅 site 有：MOONSONG CULL
   - 判定：wahapedia 缺该条目；合并以 site 为准。
2. [missing_waha] `ploys.strategic_asset[1]`（SPECTRAL NIMBUS）
   - 仅 site 有：SPECTRAL NIMBUS
   - 判定：wahapedia 缺该条目；合并以 site 为准。
3. [missing_waha] `ploys.strategic_asset[2]`（FOCUSED REFLECTION）
   - 仅 site 有：FOCUSED REFLECTION
   - 判定：wahapedia 缺该条目；合并以 site 为准。
4. [missing_waha] `ploys.strategic_asset[3]`（SPEARTIP OF THE CLAN）
   - 仅 site 有：SPEARTIP OF THE CLAN
   - 判定：wahapedia 缺该条目；合并以 site 为准。
5. [missing_waha] `ploys.strategic_asset[4]`（BLADED STANCE）
   - 仅 site 有：BLADED STANCE
   - 判定：wahapedia 缺该条目；合并以 site 为准。
6. [missing_waha] `ploys.strategic_asset[5]`（NOMAD EXECUTIONER）
   - 仅 site 有：NOMAD EXECUTIONER
   - 判定：wahapedia 缺该条目；合并以 site 为准。
7. [missing_waha] `ploys.strategic_asset[6]`（ELUSIVE PHANTASM）
   - 仅 site 有：ELUSIVE PHANTASM
   - 判定：wahapedia 缺该条目；合并以 site 为准。
8. [missing_waha] `ploys.strategic_asset[7]`（FATED SHOT）
   - 仅 site 有：FATED SHOT
   - 判定：wahapedia 缺该条目；合并以 site 为准。
9. [missing_waha] `ploys.strategic_asset[8]`（NEXUS SENTINEL）
   - 仅 site 有：NEXUS SENTINEL
   - 判定：wahapedia 缺该条目；合并以 site 为准。
10. [missing_waha] `ploys.strategic_asset[9]`（GLOAMING MANTLE）
   - 仅 site 有：GLOAMING MANTLE
   - 判定：wahapedia 缺该条目；合并以 site 为准。
11. [missing_waha] `ploys.strategic_asset[10]`（WAILS OF THE WORLD）
   - 仅 site 有：WAILS OF THE WORLD
   - 判定：wahapedia 缺该条目；合并以 site 为准。
12. [missing_waha] `ploys.strategic_asset[11]`（CLEANSING OF THE PALE MOON）
   - 仅 site 有：CLEANSING OF THE PALE MOON
   - 判定：wahapedia 缺该条目；合并以 site 为准。
13. [missing_waha] `ploys.strategic_asset[12]`（SOW THE SEEDS）
   - 仅 site 有：SOW THE SEEDS
   - 判定：wahapedia 缺该条目；合并以 site 为准。
14. [missing_waha] `ploys.strategic_asset[13]`（WIND’S GRACE）
   - 仅 site 有：WIND’S GRACE
   - 判定：wahapedia 缺该条目；合并以 site 为准。
15. [missing_waha] `ploys.strategic_asset[14]`（EARTHEN WRATH）
   - 仅 site 有：EARTHEN WRATH
   - 判定：wahapedia 缺该条目；合并以 site 为准。


### farstalker-kinband（数值 0／规则 0／文本 2／条目 0）

#### 文本不一致（2 处）

1. [wording] `faction_rules[0]|text`（Farstalker）
   - site.en＝Farstalker Kindbands move and fight instinctively, reacting to developing battlefield conditions with an inhuman speed of thought. ⏎ In the Ready step of each Strategy phase, you can change the order of up to three friendly FARSTALKER KINBAND operatives that are not within control range of enemy operatives. ⏎ Whenever it’s your turn to counteract, you can change the order of one friendly FARSTALKER KINBAND operative that’s not within control range of enemy operatives instead. This still counts as you counteracting (so activation alternates back to your opponent afterwards), but doesn’t count as that friendly operative’s counteraction for this turning point.
   - wahapedia.en＝In the Ready step of each Strategy phase, you can change the order of up to three friendly FARSTALKER KINBAND operatives that are not within control range of enemy operatives. ⏎ Whenever it’s your turn to counteract, you can change the order of one friendly FARSTALKER KINBAND operative that’s not within control range of enemy operatives instead. This still counts as you counteracting (so activation alternates back to your opponent afterwards), but doesn’t count as that friendly operative’s counteraction for this turning point.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `ploys.firefight[1]|text`（POACH）
   - site.en＝Use this firefight ploy during a friendly FARSTALKER KINBAND operative’s activation. Until the end of that activation, that operative doesn’t have to control a marker to perform the Pick Up Marker or mission actions that usually require this (taking precedence over that action’s conditions – it only needs to contest the marker).
   - wahapedia.en＝Use this firefight ploy during a friendly FARSTALKER KINBAND operative’s activation. Until the end of that activation, that operative doesn’t have to control a marker to perform the Pick Up Marker or mission actions that usually require this (this takes precedence over that action’s conditions – it only needs to contest the marker).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### fellgor-ravager（数值 0／规则 0／文本 1／条目 0）

#### 文本不一致（1 处）

1. [wording] `faction_rules[0]|text`（Frenzy）
   - site.en＝Fellgor Ravagers channel their pain into an animalistic frenzy, dismissing wounds and bursting with aggression. ⏎ Whenever a friendly FELLGOR RAVAGER operative that doesn’t have one of your Frenzy tokens would be incapacitated during the battle, it’s not incapacitated and it gains one of your Frenzy tokens. All remaining attack dice are discarded (including yours if this operative is fighting or retaliating). If it has a Conceal order, change it to Engage. ⏎ Whenever a friendly FELLGOR RAVAGER operative has one of your Frenzy tokens: ⏎ - It’s only incapacitated as detailed overleaf. ⏎ - It cannot have a Conceal order. ⏎ - It’s injured. ⏎ - It cannot perform the Pick Up Marker, unique (excluding Sweeping Blow, see VANDAL) or mission actions (excluding Breach and Operate Hatch) ⏎ - For the purpose of determining control of markers and areas of the killzone, treat its APL stat as 1. This takes precedence over any stat changes. ⏎ A friendly FELLGOR RAVAGER operative that has one of your Frenzy tokens is incapacitated when one of the following is met: ⏎ - Its activation or counteraction ends. ⏎ - An enemy operative is fighting against or retaliating against it and your opponent strikes with a critical success. ⏎ - An enemy operative is fighting against or retaliating against it and your opponent strikes it for a second time with a normal success. Note this can be strikes from two different Fight actions. ⏎ - An enemy operative is shooting it and Critical Dmg is inflicted on it. ⏎ - An enemy operative is shooting it and Normal Dmg from two or more attack dice is inflicted on it. ⏎ - The battle ends (resolve this before any victory conditions that resolve at the end of the battle). ⏎ Your opponent treats a FELLGOR RAVAGER operative as being incapacitated (instead of when it would be incapacitated normally) when it gains one of your Frenzy tokens for the purposes of scoring VPs (e.g. kill op) and faction rules that require it to be incapacitated (e.g. HAND OF THE ARCHON Power From Pain, CHAOS CULT Mutation, etc.).
   - wahapedia.en＝Whenever a friendly FELLGOR RAVAGER operative that doesn’t have one of your Frenzy tokens would be incapacitated during the battle, it’s not incapacitated and it gains one of your Frenzy tokens. All remaining attack dice are discarded (including yours if this operative is fighting or retaliating). If it has a Conceal order, change it to Engage. ⏎ Whenever a friendly FELLGOR RAVAGER operative has one of your Frenzy tokens: ⏎ It’s only incapacitated as detailed overleaf. ⏎ It cannot have a Conceal order. ⏎ It’s injured. ⏎ It cannot perform the Pick Up Marker, unique (excluding Sweeping Blow, see VANDAL) or mission actions (excluding Breach and Operate Hatch) ⏎ For the purpose of determining control of markers and areas of the killzone, treat its APL stat as 1. This takes precedence over any stat changes. ⏎ A friendly FELLGOR RAVAGER operative that has one of your Frenzy tokens is incapacitated when one of the following is met: ⏎ Its activation or counteraction ends. ⏎ An enemy operative is fighting against or retaliating against it and your opponent strikes with a critical success. ⏎ An enemy operative is fighting against or retaliating against it and your opponent strikes it for a second time with a normal success. Note this can be strikes from two different Fight actions. ⏎ An enemy operative is shooting it and Critical Dmg is inflicted on it. ⏎ An enemy operative is shooting it and Normal Dmg from two or more attack dice is inflicted on it. ⏎ The battle ends (resolve this before any victory conditions that resolve at the end of the battle). ⏎ Your opponent treats a FELLGOR RAVAGER operative as being incapacitated (instead of when it would be incapacitated normally) when it gains one of your Frenzy tokens for the purposes of scoring VPs (e.g. kill op) and faction rules that require it to be incapacitated (e.g. HAND OF THE ARCHON Power From Pain, CHAOS CULT Mutation, etc.).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### gellerpox-infected（数值 0／规则 0／文本 7／条目 0）

#### 文本不一致（7 处）

1. [wording] `equipment.faction[1]|text`（MUTATED SYMPTOMS）
   - site.en＝Once per battle, when you activate a friendly GELLERPOX INFECTED operative, you can select one additional TECHNO - CURSE for that operative to gain until the end of the turning point (it must be different from your existing TECHNO-CURSE). Note that if a rule refers to an enemy operative being affected by your selected TECHNO-CURSE rule (e.g. VULGRAR THRICE-CURSED operative’s Spread the Glorious Gifts rule), it’s affected by your additional TECHNO-CURSE rule too.
   - wahapedia.en＝Once per battle, when you activate a friendly GELLERPOX INFECTED operative, you can select one additional TECHNO-CURSE for that operative to gain until the end of the turning point (it must be different from your existing TECHNO-CURSE). Note that if a rule refers to an enemy operative being affected by your selected TECHNO-CURSE rule (e.g. VULGRAR THRICE-CURSED operative’s Spread the Glorious Gifts rule), it’s affected by your additional TECHNO-CURSE rule too.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[0]|text`（Techno-Curse）
   - site.en＝The Gellerpox is an insidious techno-curse that wends its way into cogitator systems and mechanical components, spreading its dubious gifts to the unsuspecting. ⏎ At the end of the Select Operatives step, select one TECHNO-CURSE for friendly GELLERPOX INFECTED operatives to gain for the battle. Whenever an enemy operative is within your selected TECHNO-CURSE ’s infection range, that enemy operative is affected by the symptom of the selected TECHNO-CURSE. Each TECHNO-CURSE, its infection range and its symptom is listed below: ⏎ Barrelwarp As the Gellerpox infects ranged weapons, it warps barrels and corrodes rifling, reducing the effectiveness of such weapons. Infection Range: Within 2" of a friendly GELLERPOX INFECTED operative (excluding MUTOID VERMIN), or within 3" of a friendly GELLERPOX INFECTED GLITCHLING operative. Symptom: Subtract 1 from the Atk stat of that enemy operative’s ranged weapons. ⏎ Screaming Rustspikes Blades equipped by the enemy become strange and twisted, with spikes bursting from sword grips to pierce the flesh of the wielder. Infection Range: Within control range of a friendly GELLERPOX INFECTED operative (excluding MUTOID VERMIN). Symptom: Whenever that enemy operative is fighting or retaliating against a friendly GELLERPOX INFECTED operative, if your opponent discards any attack dice as a fail, inflict 1 damage on that enemy operative. ⏎ Viral Vox-static Discordant static noise and ear-piercing screams blare over vox-channels, disrupting the enemy’s communications, breaking their chain of command and sowing fear within their ranks. Infection Range: Within 3" of a friendly GELLERPOX INFECTED operative (excluding MUTOID VERMIN), or within 4" of a friendly GELLERPOX INFECTED GLITCHLING operative. Symptom: That enemy operative’s APL stat cannot be added to (remove all positive APL stat changes it has).
   - wahapedia.en＝At the end of the Select Operatives step, select one TECHNO-CURSE for friendly GELLERPOX INFECTED operatives to gain for the battle. Whenever an enemy operative is within your selected TECHNO-CURSE’s infection range, that enemy operative is affected by the symptom of the selected TECHNO-CURSE. Each TECHNO-CURSE, its infection range and its symptom is listed below: ⏎ Barrelwarp ⏎ As the Gellerpox infects ranged weapons, it warps barrels and corrodes rifling, reducing the effectiveness of such weapons. ⏎ Infection Range: Within 2" of a friendly GELLERPOX INFECTED operative (excluding MUTOID VERMIN), or within 3" of a friendly GELLERPOX INFECTED GLITCHLING operative. ⏎ Symptom: Subtract 1 from the Atk stat of that enemy operative’s ranged weapons. ⏎ Screaming Rustspikes ⏎ Blades equipped by the enemy become strange and twisted, with spikes bursting from sword grips to pierce the flesh of the wielder. ⏎ Infection Range: Within control range of a friendly GELLERPOX INFECTED operative (excluding MUTOID VERMIN). ⏎ Symptom: Whenever that enemy operative is fighting or retaliating against a friendly GELLERPOX INFECTED operative, if your opponent discards any attack dice as a fail, inflict 1 damage on that enemy operative. ⏎ Viral Vox-static ⏎ Discordant static noise and ear-piercing screams blare over vox-channels, disrupting the enemy’s communications, breaking their chain of command and sowing fear within their ranks. ⏎ Infection Range: Within 3" of a friendly GELLERPOX INFECTED operative (excluding MUTOID VERMIN), or within 4" of a friendly GELLERPOX INFECTED GLITCHLING operative. ⏎ Symptom: That enemy operative’s APL stat cannot be added to (remove all positive APL stat changes it has).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[1]|text`（Mutoid Vermin）
   - site.en＝Tiny pests become monstrous threats under the effects of the Gellerpox, but are still grubs that can be ignored by highly trained warriors. ⏎ MUTOID VERMIN operatives cannot perform any actions other than Charge, Dash, Fall Back, Fight, Reposition and Shoot, or use any weapons that aren’t on their datacard. They can perform the Fall Back action for 1 less AP. ⏎ MUTOID VERMIN operatives cannot contest markers or areas of the killzone, and are ignored for your opponent’s kill / elimination op (when they’re incapacitated, and when determining your starting number of operatives). They’re also ignored for victory conditions and scoring VPs if either require operatives to ‘escape’, ‘survive’ or be incapacitated by enemy operatives (if they escape/survive/are incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.). ⏎ Operatives can move through MUTOID VERMIN operatives, and enemy operatives can move within control range of them. Having only MUTOID VERMIN operatives within their control range doesn’t prevent enemy operatives from performing the Charge, Dash and Reposition action, and enemy operatives can leave MUTOID VERMIN operatives’ control range when performing the Charge action.
   - wahapedia.en＝MUTOID VERMIN operatives cannot perform any actions other than Charge, Dash, Fall Back, Fight, Reposition and Shoot, or use any weapons that aren’t on their datacard. They can perform the Fall Back action for 1 less AP. ⏎ MUTOID VERMIN operatives cannot contest markers or areas of the killzone, and are ignored for your opponent’s kill/elimination op (when they’re incapacitated, and when determining your starting number of operatives). They’re also ignored for victory conditions and scoring VPs if either require operatives to ‘escape’, ‘survive’ or be incapacitated by enemy operatives (if they escape/survive/are incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.). ⏎ Operatives can move through MUTOID VERMIN operatives, and enemy operatives can move within control range of them. Having only MUTOID VERMIN operatives within their control range doesn’t prevent enemy operatives from performing the Charge, Dash and Reposition action, and enemy operatives can leave MUTOID VERMIN operatives’ control range when performing the Charge action.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `faction_rules[2]|text`（Nightmare Hulks）
   - site.en＝Several among the infected have had their forms bloated and swollen into enormous twisted creatures, blessed with the bounteous gifts of Nurgle. Though made powerful by such mutations, these monstrosities are somewhat clumsy in their movements. ⏎ Whenever your opponent is selecting a valid target, friendly GELLERPOX INFECTED NIGHTMARE HULK operatives cannot use Light terrain for cover. While this can allow such operatives to be targeted (assuming they’re visible), it doesn’t remove their cover save (if any). ⏎ Friendly GELLERPOX INFECTED NIGHTMARE HULK operatives cannot perform unique actions. You must spend 1 additional AP for friendly GELLERPOX INFECTED NIGHTMARE HULK operatives (excluding VULGRAR THRICE-CURSED) to perform the Pick Up Marker and mission actions (excluding Breach and Operate Hatch).
   - wahapedia.en＝Whenever your opponent is selecting a valid target, friendly GELLERPOX INFECTED NIGHTMARE HULK operatives cannot use Light terrain for cover. While this can allow such operatives to be targeted (assuming they’re visible), it doesn’t remove their cover save (if any). ⏎ Friendly GELLERPOX INFECTED NIGHTMARE HULK operatives cannot perform unique actions. You must spend 1 additional AP for friendly GELLERPOX INFECTED NIGHTMARE HULK operatives (excluding VULGRAR THRICE-CURSED) to perform the Pick Up Marker and mission actions (excluding Breach and Operate Hatch).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
5. [wording] `faction_rules[3]|text`（Revoltingly Resilient）
   - site.en＝The monstrous transformations wrought upon these hulking brutes have rendered their aberrant physiologies incredibly resistant to harm. ⏎ Whenever an attack dice inflicts damage of 3 or more on a friendly GELLERPOX INFECTED NIGHTMARE HULK or GELLERPOX INFECTED MUTANT operative, roll one D6: on a 4+, subtract 1 from that inflicted damage.
   - wahapedia.en＝Whenever an attack dice inflicts damage of 3 or more on a friendly GELLERPOX INFECTED NIGHTMARE HULK or GELLERPOX INFECTED MUTANT operative, roll one D6: on a 4+, subtract 1 from that inflicted damage.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
6. [wording] `operatives[0].abilities[0]|text`（Spread the Glorious Gifts）
   - site.en＝Once per battle STRATEGIC GAMBIT. Select one objective marker this operative controls to gain one of your Techno-curse tokens. It cannot be an objective marker within control range of an enemy operative. Whenever that objective marker is within control range of an enemy operative, that operative is affected by your selected TECHNO - CURSE rule and an additional rule determined by your TECHNO-CURSE, as shown below. You cannot use this STRATEGIC GAMBIT while this operative is within control range of an enemy operative. Barrelwarp: No additional effect. Screaming Rustspikes: This TECHNO-CURSE inflicts 2 damage on that enemy operative (instead of 1). Viral Vox-static: Whenever that enemy operative is activated, subtract 1 from its APL stat until the end of its activation.
   - wahapedia.en＝Once per battle STRATEGIC GAMBIT. Select one objective marker this operative controls to gain one of your Techno-curse tokens. It cannot be an objective marker within control range of an enemy operative. Whenever that objective marker is within control range of an enemy operative, that operative is affected by your selected TECHNO-CURSE rule and an additional rule determined by your TECHNO-CURSE, as shown below. You cannot use this STRATEGIC GAMBIT while this operative is within control range of an enemy operative. Barrelwarp: No additional effect. Screaming Rustspikes: This TECHNO-CURSE inflicts 2 damage on that enemy operative (instead of 1). Viral Vox-static: Whenever that enemy operative is activated, subtract 1 from its APL stat until the end of its activation.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
7. [wording] `operatives[1].abilities[0]|text`（Tentacled Grasp）
   - site.en＝Whenever an enemy operative would perform the Fall Back action while within control range of this operative, you can use this rule. If you do, roll one D6, adding 1 to the result if that enemy operative has a Wounds stat of 8 or less: on a 4+, that enemy operative cannot perform that action during that activation / counteraction (the AP spent on it isn’t refunded).
   - wahapedia.en＝Whenever an enemy operative would perform the Fall Back action while within control range of this operative, you can use this rule. If you do, roll one D6, adding 1 to the result if that enemy operative has a Wounds stat of 8 or less: on a 4+, that enemy operative cannot perform that action during that activation/counteraction (the AP spent on it isn’t refunded).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### goremonger（数值 0／规则 0／文本 6／条目 0）

#### 文本不一致（6 处）

1. [wording] `faction_rules[0]|text`（Runes of Khorne）
   - site.en＝Khornate runes carved into the flesh of Goremongers give them an infernal resistance to ranged attacks. ⏎ Each friendly GOREMONGER operative cannot lose more than 8 wounds per Shoot action.
   - wahapedia.en＝Each friendly GOREMONGER operative cannot lose more than 8 wounds per Shoot action.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（Gore Tanks）
   - site.en＝Goremongers’ tanks contain a concoction of stimms, recombinant proteins and alchemical fuel. This cocktail energises the carrier, but the tanks require a constant supply of blood and gore for the infernal alchemy to function at peak efficiency. ⏎ Each friendly GOREMONGER operative has a GORE TANK that has three levels: full, half and empty. They start the battle at half. Whenever a GORE TANK increases, it goes up one level; whenever it decreases, it goes down one level. A GORE TANK cannot increase when it’s already full, or decrease when it’s already empty (see diagram on other side). ⏎ Whenever a friendly GOREMONGER operative incapacitates an operative within its control range, or visible to and within 2" of it, you can increase its GORE TANK. ⏎ Whenever a friendly GOREMONGER operative uses a SANGUAVITAE rule, you must decrease its GORE TANK.
   - wahapedia.en＝Each friendly GOREMONGER operative has a GORE TANK that has three levels: full, half and empty. They start the battle at half. Whenever a GORE TANK increases, it goes up one level; whenever it decreases, it goes down one level. A GORE TANK cannot increase when it’s already full, or decrease when it’s already empty (see diagram on other side). ⏎ Whenever a friendly GOREMONGER operative incapacitates an operative within its control range, or visible to and within 2" of it, you can increase its GORE TANK. ⏎ Whenever a friendly GOREMONGER operative uses a SANGUAVITAE rule, you must decrease its GORE TANK.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[2]|text`（Sanguavitae）
   - site.en＝The blood-infused concoction within the Goremongers’ tanks is known as sanguavitae. Empowered by this fluid, they can undertake gore-drenched deeds far beyond the capabilities of most Humans. Through these acts they emulate Bloodletters and venerate Khorne. ⏎ Each SANGUAVITAE rule specifies when it can be used, and you must decrease the operative’s GORE TANK to do so. You cannot use the same SANGUAVITAE rule more than once per activation or counteraction, and you cannot use more than two SANGUAVITAE rules per activation or counteraction. You cannot use Mania and Fury during the same activation.
   - wahapedia.en＝Each SANGUAVITAE rule specifies when it can be used, and you must decrease the operative’s GORE TANK to do so. You cannot use the same SANGUAVITAE rule more than once per activation or counteraction, and you cannot use more than two SANGUAVITAE rules per activation or counteraction. You cannot use Mania and Fury during the same activation.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `operatives[1].abilities[0]|text`（Obsessive Bloodlust）
   - site.en＝Once per turning point, when a friendly operative with this rule ends the Fight action, if it’s no longer within control range of enemy operatives, you can use this rule. If you do, it can immediately perform a free Charge action (even if it’s already performed the Charge action during that activation), but it cannot move more than 2" during that action. Doing so doesn’t prevent it from performing the Charge, Dash or Reposition action afterwards during that activation.
   - wahapedia.en＝Once per turning point, when an operative with this rule ends the Fight action, if it’s no longer within control range of enemy operatives, you can use this rule. If you do, it can immediately perform a free Charge action (even if it’s already performed the Charge action during that activation), but it cannot move more than 2" during that action. Doing so doesn’t prevent it from performing the Charge, Dash or Reposition action afterwards during that activation.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
5. [wording] `operatives[6].abilities[1]|text`（Rooftop Stalker）
   - site.en＝Whenever this operative is fighting during an activation in which it drop ped from Vantage terrain at least 2" higher than the killzone floor, or whenever this operative is fighting against an enemy operative that’s on Vantage terrain at least 2" higher than the killzone floor, this operative’s melee weapons have the Relentless weapon rule.
   - wahapedia.en＝Whenever this operative is fighting during an activation in which it dropped from Vantage terrain at least 2" higher than the killzone floor, or whenever this operative is fighting against an enemy operative that’s on Vantage terrain at least 2" higher than the killzone floor, this operative’s melee weapons have the Relentless weapon rule.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
6. [wording] `ploys.firefight[3]|text`（LACERATE FLESH）
   - site.en＝Use this firefight ploy when a friendly GOREMONGER operative with an empty GORE TANK is activated or counteracts. Increase that operative’s GORE TANK. At the end of that activation /counteraction, decrease its GORE TANK (you cannot use this decrease to use a SANGUAVITAE rule); if you cannot decrease its GORE TANK, inflict D3 damage on it.
   - wahapedia.en＝Use this firefight ploy when a friendly GOREMONGER operative with an empty GORE TANK is activated or counteracts. Increase that operative’s GORE TANK. At the end of that activation/counteraction, decrease its GORE TANK (you cannot use this decrease to use a SANGUAVITAE rule); if you cannot decrease its GORE TANK, inflict D3 damage on it.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### hand-of-the-archon（数值 0／规则 0／文本 3／条目 0）

#### 文本不一致（3 处）

1. [wording] `equipment.faction[0]|text`（CHAIN SNARE）
   - site.en＝Whenever an enemy operative would perform the Fall Back action while within control range of a friendly HAND OF THE ARCHON operative, if no other enemy operatives are within that friendly operative’s control range, you can use this rule. If you do, roll two D6, or one D6 if that enemy operative has a higher Wounds stat than that friendly operative. If any result is a 4+, that enemy operative cannot perform that action during that activation / counteraction (no AP are spent on it), and you cannot use this rule again during this turning point.
   - wahapedia.en＝Whenever an enemy operative would perform the Fall Back action while within control range of a friendly HAND OF THE ARCHON operative, if no other enemy operatives are within that friendly operative’s control range, you can use this rule. If you do, roll two D6, or one D6 if that enemy operative has a higher Wounds stat than that friendly operative. If any result is a 4+, that enemy operative cannot perform that action during that activation/counteraction (no AP are spent on it), and you cannot use this rule again during this turning point.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[0]|text`（Power From Pain）
   - site.en＝The Drukhari feed on the souls of their slain and tortured victims, drawing sustenance from the terrible agonies they inflict. ⏎ After a friendly HAND OF THE ARCHON operative performs an action, it gains one of your Pain tokens if: ⏎ - An enemy operative was injured during that action, but was not incapacitated. ⏎ - An enemy operative was incapacitated during that action. If that enemy operative had a Wounds stat of 12 or more, that friendly operative gains two of your Pain tokens instead. ⏎ You can spend friendly operatives’ Pain tokens on invigorations when the ‘when’ condition is met. You cannot use more than one invigoration per activation or counteraction, except Stimulated Senses, which can be used once per activation or counteraction in addition to another invigoration.
   - wahapedia.en＝After a friendly HAND OF THE ARCHON operative performs an action, it gains one of your Pain tokens if: ⏎ An enemy operative was injured during that action, but was not incapacitated. ⏎ An enemy operative was incapacitated during that action. If that enemy operative had a Wounds stat of 12 or more, that friendly operative gains two of your Pain tokens instead. ⏎ You can spend friendly operatives’ Pain tokens on invigorations when the ‘when’ condition is met. You cannot use more than one invigoration per activation or counteraction, except Stimulated Senses, which can be used once per activation or counteraction in addition to another invigoration.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[2]|text`（Rifles）
   - site.en＝The long-barrelled splinter rifles carried by Kabalite Warriors are incredibly accurate in the hands of a skilled user. ⏎ Whenever a friendly HAND OF THE ARCHON operative is shooting with a splinter rifle during an activation in which it hasn’t performed the Charge, Fall Back or Reposition action, that weapon has the Accurate 1 weapon rule. Note that operative isn’t restricted from performing those actions after shooting.
   - wahapedia.en＝Whenever a friendly HAND OF THE ARCHON operative is shooting with a splinter rifle during an activation in which it hasn’t performed the Charge, Fall Back or Reposition action, that weapon has the Accurate 1 weapon rule. Note that operative isn’t restricted from performing those actions after shooting.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### hearthkyn-salvager（数值 0／规则 0／文本 3／条目 5）

- 说明：特工 ordinal 两源错位（9 对按英文名重配）

#### 文本不一致（3 处）

1. [wording] `equipment.faction[0]|text`（PLASMA KNIVES）
   - site.en＝Friendly HEARTHKYN SALVAGER operatives have the following melee weapon. Note that the FIELD MEDIC operative already has this weapon but with better stats; in that instance, use the better version. Plasma Knives NAME ATK HIT DMG Plasma Knives 3 4+ 3/5 WR Lethal 5+
   - wahapedia.en＝Friendly HEARTHKYN SALVAGER operatives have the following melee weapon. Note that the FIELD MEDIC operative already has this weapon but with better stats; in that instance, use the better version. Plasma knife NAME ATK HIT DMG Plasma knife 3 4+ 3/5 WR Lethal 5+
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `equipment.faction[1]|text`（EXCAVATION TOOLS）
   - site.en＝Friendly HEARTHKYN SALVAGER operatives can perform the Pick Up Marker action for 1 less AP, and don’t have to control the marker to do so (taking precedence over that action’s conditions – they only need to contest the marker).
   - wahapedia.en＝Friendly HEARTHKYN SALVAGER operatives can perform the Pick Up Marker action for 1 less AP, and don’t have to control the marker to do so (this takes precedence over that action’s conditions – they only need to contest the marker).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[0]|text`（Grudge）
   - site.en＝If a particular foe shames or insults the Kin gravely enough, they will become the subject of a Grudge. To destroy this most hated enemy, the Kin will go to any lengths, even if it is to their own detriment. ⏎ Whenever an enemy operative incapacitates a friendly HEARTHKYN SALVAGER operative, that enemy operative gains one of your Grudge tokens for the battle. ⏎ Whenever a friendly HEARTHKYN SALVAGER operative is shooting against, fighting against or retaliating against an enemy operative, for each of your Grudge tokens that enemy operative has, you can retain one of your normal successes as a critical success instead (including any normal successes already retained as a result of the Accurate weapon rule). Note that Grudge tokens aren’t removed when you do this.
   - wahapedia.en＝Whenever an enemy operative incapacitates a friendly HEARTHKYN SALVAGER operative, that enemy operative gains one of your Grudge tokens for the battle. ⏎ Whenever a friendly HEARTHKYN SALVAGER operative is shooting against, fighting against or retaliating against an enemy operative, for each of your Grudge tokens that enemy operative has, you can retain one of your normal successes as a critical success instead (including any normal successes already retained as a result of the Accurate weapon rule). Note that Grudge tokens aren’t removed when you do this.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。

#### 条目差异（5 处）

1. [missing_site] `operatives[0].abilities[waha:2]`（Brawler）
   - 仅 wahapedia 有：Brawler
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
2. [missing_site] `operatives[0].abilities[waha:3]`（KNUX SMASH）
   - 仅 wahapedia 有：KNUX SMASH
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
3. [missing_site] `operatives[0].weapons[waha:8]`（Autoch-pattern bolt pistol）
   - 仅 wahapedia 有：Autoch-pattern bolt pistol
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
4. [missing_site] `operatives[0].weapons[waha:9]`（Concussion knux）
   - 仅 wahapedia 有：Concussion knux
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
5. [missing_waha] `operatives[1]`（Hearthkyn Dôzr）
   - 仅 site 有：Hearthkyn Dôzr
   - 判定：wahapedia 缺该条目；合并以 site 为准。
   - 备注：site ordinal=1；wahapedia 将其内容并到前一特工卡（site operatives[0]）名下：多出武器 Autoch-pattern bolt pistol、Concussion knux、多出能力 Brawler、KNUX SMASH


### hernkyn-yaegir（数值 0／规则 1／文本 3／条目 0）

#### 规则不一致（1 处）

1. [weapon_rules] `operatives[5].weapons[0]|rules`（Magna-coil rifle (concealed)）
   - site＝["Devastating 3", "Heavy", "Piercing 1", "Silent", "Conceal ed Position *"]
   - wahapedia＝["Devastating 3", "Heavy", "Piercing 1", "Silent", "Concealed Position*"]
   - 裁定：取 wahapedia；依据：同上：官方原文规则名 “Concealed Position*” 无内部空格；site 版 “Conceal ed Position *” 为解析断词错误。

#### 文本不一致（3 处）

1. [wording] `faction_rules[0]|text`（Resourceful）
   - site.en＝Hernkyn Yaegirs are self-sufficiency specialists. They are also skilled warriors who, usually unsupported, embark upon missions equipped for countless contingencies. This allows them to adapt to hazardous environments and enemy actions with decisive speed. ⏎ In the Ready step of each Strategy phase after the first, you gain Resourceful points determined by the number of friendly HERNKYN YAEGIR operatives in the killzone that aren’t within control range of enemy operatives. At the end of each turning point, discard your Resourceful points. ⏎ OPERATIVES RESOURCEFUL POINTS 5+ 2 1-4 1 ⏎ You can spend 1 of your Resourceful points during each activation of each friendly HERNKYN YAEGIR operative to do one of the following: ⏎ - Before or after it performs an action, if it’s not within control range of enemy operatives, you can use this rule. If you do, add 1 to that friendly operative’s APL stat until the end of its activation. ⏎ - When it’s activated, if it’s not within control range of enemy operatives, it regains up to D3+1 lost wounds.
   - wahapedia.en＝In the Ready step of each Strategy phase after the first, you gain Resourceful points determined by the number of friendly HERNKYN YAEGIR operatives in the killzone that aren’t within control range of enemy operatives. At the end of each turning point, discard your Resourceful points. ⏎ OPERATIVES ⏎ RESOURCEFUL POINTS ⏎ 5+ ⏎ 2 ⏎ 1-4 ⏎ 1 ⏎ You can spend 1 of your Resourceful points during each activation of each friendly HERNKYN YAEGIR operative to do one of the following: ⏎ Before or after it performs an action, if it’s not within control range of enemy operatives, you can use this rule. If you do, add 1 to that friendly operative’s APL stat until the end of its activation. ⏎ When it’s activated, if it’s not within control range of enemy operatives, it regains up to D3+1 lost wounds.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（Dauntless Explorers）
   - site.en＝The first of their kindred to set foot on new worlds, Yaegirs are frequently deployed for extended periods and are experts in swiftly evaluating and exploiting their area of operations. ⏎ STRATEGIC GAMBIT in the first turning point. Each friendly HERNKYN YAEGIR operative wholly within your drop zone can immediately perform a free Reposition action. Each that does so must end that move wholly within 4" of your drop zone.
   - wahapedia.en＝STRATEGIC GAMBIT in the first turning point. Each friendly HERNKYN YAEGIR operative wholly within your drop zone can immediately perform a free Reposition action. Each that does so must end that move wholly within 4" of your drop zone.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `ploys.strategy[0]|text`（HIDDEN ENGAGEMENT）
   - site.en＝Whenever a friendly HERNKYN YAEGIR operative is shooting, if it’s in cover from the target’s perspective, that friendly operative’s weapons have the Ceaseless weapon rule. If one of its weapons already has Ceaseless, it has both Ceaseless and Balanced. Note that your opponent still determines the targeting lines for this (i.e. they decide which point of their operative’s base targeting lines are drawn from).
   - wahapedia.en＝Whenever a friendly HERNKYN YAEGIR operative is shooting, if it’s in cover from the target’s perspective, that friendly operative’s weapons have the Ceaseless weapon rule; if a weapon already has that weapon rule, it has the Ceaseless and Balanced weapon rules. Note that your opponent still determines the targeting lines for this (i.e. they decide which point of their operative’s base targeting lines are drawn from).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### hierotek-circle（数值 0／规则 0／文本 4／条目 0）

#### 文本不一致（4 处）

1. [wording] `faction_rules[0]|text`（Reanimation Protocols）
   - site.en＝The body of a slain Necron becomes wreathed in an eerie glow. Severed limbs reattach and broken bodies reform in a shower of emerald sparks. Eye-lenses flicker once more and the Necron rises again to rejoin the fight. ⏎ The first time each friendly HIEROTEK CIRCLE operative is incapacitated, before it’s removed from the killzone, place one of your Reanimation markers within its control range. Then remove it as incapacitated, also removing any tokens and rules effects it had (e.g. CHRONOMANCER operative’s Chronometron action, Poison tokens, APL stat changes, being implanted, etc.). ⏎ In the Ready step of each Strategy phase, select one of your Reanimation markers and roll one D6: on a 1-2, leave that Reanimation marker in the killzone and repeat this process with a different one of your Reanimation markers (if any); on a 3+, an operative is REANIMATED. ⏎ You can only select each of your Reanimation markers once per turning point, and once you roll a 3+, you don’t select any more for that turning point. Whenever an operative is REANIMATED: ⏎ - Set up the operative that Reanimation marker was placed for (it’s no longer incapacitated). It must be placed within 3" of that Reanimation marker and not within control range of enemy operatives (if you cannot do so, treat the roll as 1-2 instead). ⏎ - It has 1 wound remaining. ⏎ - It has an order of your choice and is ready. ⏎ - Remove that Reanimation marker. ⏎ As REANIMATED operatives are no longer incapacitated, for the purposes of the kill op, this means your opponent’s kill grade can go down during the battle (they lose VP accordingly). However, it won’t retroactively change any other VPs your opponent has scored, e.g. from tac ops.
   - wahapedia.en＝The first time each friendly HIEROTEK CIRCLE operative is incapacitated, before it’s removed from the killzone, place one of your Reanimation markers within its control range. Then remove it as incapacitated, also removing any tokens and rules effects it had (e.g. CHRONOMANCER operative’s Chronometron action, Poison tokens, APL stat changes, being implanted, etc.). ⏎ In the Ready step of each Strategy phase, select one of your Reanimation markers and roll one D6: on a 1-2, leave that Reanimation marker in the killzone and repeat this process with a different one of your Reanimation markers (if any); on a 3+, an operative is REANIMATED. ⏎ You can only select each of your Reanimation markers once per turning point, and once you roll a 3+, you don’t select any more for that turning point. Whenever an operative is REANIMATED: ⏎ Set up the operative that Reanimation marker was placed for (it’s no longer incapacitated). It must be placed within 3" of that Reanimation marker and not within control range of enemy operatives (if you cannot do so, treat the roll as 1-2 instead). ⏎ It has 1 wound remaining. ⏎ It has an order of your choice and is ready. ⏎ Remove that Reanimation marker. ⏎ As REANIMATED operatives are no longer incapacitated, for the purposes of the kill op, this means your opponent’s kill grade can go down during the battle (they lose VP accordingly). However, it won’t retroactively change any other VPs your opponent has scored, e.g. from tac ops.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（Magnify）
   - site.en＝Necron Crypteks may impose their will over their thralls and underlings, projecting their consciousness into these lesser beings in order to enhance their combat ability and ensure the obliteration of the enemy. ⏎ Some HIEROTEK CIRCLE APPRENTEK and HIEROTEK CIRCLE CRYPTEK weapons in this team’s rules have the Magnify weapon rule below. ⏎ * Magnify: Whenever this operative is performing the Shoot action with this weapon, if the target is visible to this operative, and another friendly HIEROTEK CIRCLE APPRENTEK or HIEROTEK CIRCLE CRYPTEK operative that has an Engage order and isn’t within control range of enemy operatives is visible to this operative, you can use this rule. If you do, treat that operative as the active operative for the purposes of determining a valid target, cover and obscured. If you do, this weapon has the Ceaseless weapon rule until the end of that action.
   - wahapedia.en＝Some HIEROTEK CIRCLE APPRENTEK and HIEROTEK CIRCLE CRYPTEK weapons in this team’s rules have the Magnify weapon rule below. ⏎ *Magnify: Whenever this operative is performing the Shoot action with this weapon, if the target is visible to this operative, and another friendly HIEROTEK CIRCLE APPRENTEK or HIEROTEK CIRCLE CRYPTEK operative that has an Engage order and isn’t within control range of enemy operatives is visible to this operative, you can use this rule. If you do, treat that operative as the active operative for the purposes of determining a valid target, cover and obscured. If you do, this weapon has the Ceaseless weapon rule until the end of that action.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[2]|text`（Living Metal）
   - site.en＝The Necrons’ semi-sentient metal skin enables them to heal devastating damage in the midst of battle. ⏎ In the Ready step of each Strategy phase, before resolving all other faction rules in this step (e.g. Reanimation Protocols), each friendly HIEROTEK CIRCLE operative regains up to D3+1 lost wounds (roll separately for each).
   - wahapedia.en＝In the Ready step of each Strategy phase, before resolving all other faction rules in this step (e.g. Reanimation Protocols), each friendly HIEROTEK CIRCLE operative regains up to D3+1 lost wounds (roll separately for each).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `operatives[6].abilities[0]|text`（Deathmarked）
   - site.en＝Whenever this operative ends the Shoot action, the target gains one of your DEATHMARK ed tokens if it wasn’t incapacitated (the primary target, if relevant). Whenever a friendly HIEROTEK CIRCLE DEATHMARK operative is shooting an enemy operative that has one of your Deathmarked tokens, that friendly operative’s ranged weapons have the Seek weapon rule.
   - wahapedia.en＝Whenever this operative ends the Shoot action, the target gains one of your DEATHMARKed tokens if it wasn’t incapacitated (the primary target, if relevant). Whenever a friendly HIEROTEK CIRCLE DEATHMARK operative is shooting an enemy operative that has one of your Deathmarked tokens, that friendly operative’s ranged weapons have the Seek weapon rule.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### hunter-clade（数值 0／规则 0／文本 2／条目 0）

#### 文本不一致（2 处）

1. [wording] `faction_rules[0]|text`（Doctrina Imperatives）
   - site.en＝Tech-Priests dictate protocols for the Hunter Clade to follow as they move through their mission, straining the programming of the Skitarii and Sicarians in order to optimise their current status, to the detriment of all else. ⏎ At the end of the Select Operatives step, select one DOCTRINA IMPERATIVE to be a Primary Mode for your kill team until the end of the battle (note that selecting a Primary Mode doesn’t automatically give you the effects of that DOCTRINA IMPERATIVE for the battle; you must still select it as a STRATEGIC GAMBIT, as below). ⏎ STRATEGIC GAMBIT. Select one DOCTRINA IMPERATIVE for friendly HUNTER CLADE operatives to have until the Ready step of the next Strategy phase. Each DOCTRINA IMPERATIVE has both an Optimisation and a Deprecation rule. Both are in effect while your kill team has that DOCTRINA IMPERATIVE. Once per battle, when you select the DOCTRINA IMPERATIVE that’s your kill team’s Primary Mode, you can ignore its Deprecation rule. ⏎ Protector Imperative Optimisation: Friendly HUNTER CLADE operatives’ ranged weapons have the Ceaseless weapon rule. Deprecation: Worsen the Hit stat of friendly HUNTER CLADE operatives’ melee weapons by 1. This isn’t cumulative with being injured. ⏎ Conqueror Imperative Optimisation: Friendly HUNTER CLADE operatives’ melee weapons have the Ceaseless weapon rule. Deprecation: Worsen the Hit stat of friendly HUNTER CLADE operatives’ ranged weapons by 1. This isn’t cumulative with being injured. ⏎ Bulwark Imperative Optimisation: Normal Dmg of 3 or more inflicts 1 less damage on friendly HUNTER CLADE operatives. Deprecation: Subtract 1" from the Move stat of friendly HUNTER CLADE operatives. ⏎ Aggressor Imperative Optimisation: Add 1" to the Move stat of friendly HUNTER CLADE operatives. Deprecation: Worsen the Save stat of friendly HUNTER CLADE operatives by 1. ⏎ Neutral Imperative Optimisation: None. Deprecation: None.
   - wahapedia.en＝At the end of the Select Operatives step, select one DOCTRINA IMPERATIVE to be a Primary Mode for your kill team until the end of the battle (note that selecting a Primary Mode doesn’t automatically give you the effects of that DOCTRINA IMPERATIVE for the battle; you must still select it as a STRATEGIC GAMBIT, as below). ⏎ STRATEGIC GAMBIT. Select one DOCTRINA IMPERATIVE for friendly HUNTER CLADE operatives to have until the Ready step of the next Strategy phase. Each DOCTRINA IMPERATIVE has both an Optimisation and a Deprecation rule. Both are in effect while your kill team has that DOCTRINA IMPERATIVE. Once per battle, when you select the DOCTRINA IMPERATIVE that’s your kill team’s Primary Mode, you can ignore its Deprecation rule. ⏎ Protector Imperative ⏎ Optimisation: Friendly HUNTER CLADE operatives’ ranged weapons have the Ceaseless weapon rule. ⏎ Deprecation: Worsen the Hit stat of friendly HUNTER CLADE operatives’ melee weapons by 1. This isn’t cumulative with being injured. ⏎ Conqueror Imperative ⏎ Optimisation: Friendly HUNTER CLADE operatives’ melee weapons have the Ceaseless weapon rule. ⏎ Deprecation: Worsen the Hit stat of friendly HUNTER CLADE operatives’ ranged weapons by 1. This isn’t cumulative with being injured. ⏎ Bulwark Imperative ⏎ Optimisation: Normal Dmg of 3 or more inflicts 1 less damage on friendly HUNTER CLADE operatives. ⏎ Deprecation: Subtract 1" from the Move stat of friendly HUNTER CLADE operatives. ⏎ Aggressor Imperative ⏎ Optimisation: Add 1" to the Move stat of friendly HUNTER CLADE operatives. ⏎ Deprecation: Worsen the Save stat of friendly HUNTER CLADE operatives by 1. ⏎ Neutral Imperative ⏎ Optimisation: None. ⏎ Deprecation: None.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `ploys.firefight[3]|text`（OMNISSIAH’S IMPERATIVE）
   - site.en＝$19
   - wahapedia.en＝Use this firefight ploy during a friendly HUNTER CLADE operative’s activation. Alternatively, use it when an enemy operative is shooting a friendly HUNTER CLADE operative, at the end of the Roll Attack Dice step. Until the Ready step of the next Strategy phase, that friendly operative has an additional rule determined by its current DOCTRINA IMPERATIVE as follows: Protector: This operative’s ranged weapons have the Severe weapon rule. Conqueror: Whenever this operative is fighting, after resolving your first attack dice during that sequence, you can immediately resolve another (before your opponent). Bulwark: Improve this operative’s Save stat by 1. In addition, whenever an operative is shooting this operative, you can collect and roll one additional defence dice. If you use this ploy during a Shoot action, this operative’s Save stat is changed immediately (this takes precedence over the core rules). Aggressor: You can ignore the first vertical distance of 2" this operative moves during one climb up. Neutral: None. Note that you can use this ploy after rolling attack or defence dice for this operative, or before or after retaining or re-rolling those dice.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### imperial-navy-breacher（数值 0／规则 0／文本 3／条目 4）

- 说明：特工 ordinal 两源错位（7 对按英文名重配）

#### 文本不一致（3 处）

1. [wording] `faction_rules[0]|text`（Void Armour）
   - site.en＝The armour worn by Imperial Navy Armsmen is void-sealed, meaning that they can fight in environments devoid of gravity or atmosphere. Such armour also serves to protect them from explosive blasts and flaming torrents. ⏎ Whenever an operative is shooting a friendly IMPERIAL NAVY BREACHER operative, if the ranged weapon in that sequence has the Blast or Torrent weapon rule (excluding weapons that have a sweeping profile), you can re-roll one of your defence dice, or up to two of your defence dice if that friendly operative is a GRENADIER. ⏎ Friendly IMPERIAL NAVY BREACHER operatives aren’t affected by the x" Devastating x weapon rule (i.e. Devastating with a distance) unless they are the target during that sequence.
   - wahapedia.en＝Whenever an operative is shooting a friendly IMPERIAL NAVY BREACHER operative, if the ranged weapon in that sequence has the Blast or Torrent weapon rule (excluding weapons that have a sweeping profile), you can re-roll one of your defence dice, or up to two of your defence dice if that friendly operative is a GRENADIER. ⏎ Friendly IMPERIAL NAVY BREACHER operatives aren’t affected by the x" Devastating x weapon rule (i.e. Devastating with a distance) unless they are the target during that sequence.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（Breach and Clear）
   - site.en＝Methodical, professional and well-drilled, Imperial Navy Breachers work as a unit to breach and clear the corridors and chambers of enemy voidcraft, space hulks, orbital stations and more. ⏎ Once per turning point, when a ready friendly IMPERIAL NAVY BREACHER operative is activated, you can use this rule. If you do, select one other ready friendly IMPERIAL NAVY BREACHER operative visible to and within 3" of that operative. When that first friendly operative is expended, you can activate that other friendly operative before your opponent activates. When that other operative is expended, your opponent then activates as normal.
   - wahapedia.en＝Once per turning point, when a ready friendly IMPERIAL NAVY BREACHER operative is activated, you can use this rule. If you do, select one other ready friendly IMPERIAL NAVY BREACHER operative visible to and within 3" of that operative. When that first friendly operative is expended, you can activate that other friendly operative before your opponent activates. When that other operative is expended, your opponent then activates as normal.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `operatives[5].abilities[1]|text`（Expendable）
   - site.en＝This operative is ignored for your opponent’s kill / elimination op (when it’s incapacitated, and when determining your starting number of operatives). It’s also ignored for victory conditions and scoring VPs if either require operatives to ‘escape’, ‘survive’ or be incapacitated by enemy operatives (if it escapes/survives/is incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.).
   - wahapedia.en＝This operative is ignored for your opponent’s kill/elimination op (when it’s incapacitated, and when determining your starting number of operatives). It’s also ignored for victory conditions and scoring VPs if either require operatives to ‘escape’, ‘survive’ or be incapacitated by enemy operatives (if it escapes/survives/is incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。

#### 条目差异（4 处）

1. [missing_site] `operatives[2].abilities[waha:1]`（Machine）
   - 仅 wahapedia 有：Machine
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
2. [missing_site] `operatives[2].abilities[waha:2]`（Expendable）
   - 仅 wahapedia 有：Expendable
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
3. [missing_site] `operatives[2].abilities[waha:3]`（SPOT）
   - 仅 wahapedia 有：SPOT
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
4. [missing_waha] `operatives[3]`（Navis C.A.T. Unit）
   - 仅 site 有：Navis C.A.T. Unit
   - 判定：wahapedia 缺该条目；合并以 site 为准。
   - 备注：site ordinal=3；wahapedia 将其内容并到前一特工卡（site operatives[2]）名下：多出武器 无、多出能力 Machine、Expendable、SPOT


### inquisitorial-agent（数值 0／规则 0／文本 5／条目 0）

#### 文本不一致（5 处）

1. [wording] `faction_rules[0]|text`（Inquisitorial Requisition）
   - site.en＝Few authorities in the Imperium have greater jurisdiction than the Inquisition. An Inquisitor can, on a whim, requisition forces from virtually any of the Imperium’s military branches. ⏎ REQUISITIONED operatives can be taken from one of the following groups to supplement an INQUISITORIAL AGENT kill team, as specified in this kill team’s selection rules: ⏎ - DEATH KORPS ⏎ - EXACTION SQUAD ⏎ - IMPERIAL NAVY BREACHER ⏎ - KASRKIN ⏎ - SISTER OF SILENCE ⏎ - TEMPESTUS SCION ⏎ These operatives have their faction keyword replaced in all instances on their datacards with INQUISITORIAL AGENT (unless they already have it). You cannot use ploys and equipment associated with a REQUISITIONED operative’s former faction keyword, and you cannot use a REQUISITIONED operative’s former faction rules unless specified on their Inquisitorial Requisition card (it only applies to those REQUISITIONED operatives). Note that with their new faction keyword, REQUISITIONED operatives can interact with the INQUISITORIAL AGENT rules. ⏎ For example, a REQUISITIONED VOX-OPERATOR operative from the DEATH KORPS group would have its DEATH KORPS keyword replaced in all instances on its datacard with INQUISITORIAL AGENT. This allows you to select any other friendly INQUISITORIAL AGENT operative for its Signal unique action. However, the Guardsman Orders faction rule isn’t permitted, so its Relay Orders additional rule would be ignored. It would now also be a valid operative for the INQUISITORIAL AGENT MYSTIC operative’s Scry unique action.
   - wahapedia.en＝REQUISITIONED operatives can be taken from one of the following groups to supplement an INQUISITORIAL AGENT kill team, as specified in this kill team’s selection rules: ⏎ DEATH KORPS ⏎ EXACTION SQUAD ⏎ IMPERIAL NAVY BREACHER ⏎ KASRKIN ⏎ SISTER OF SILENCE ⏎ TEMPESTUS SCION ⏎ These operatives have their faction keyword replaced in all instances on their datacards with INQUISITORIAL AGENT (unless they already have it). You cannot use ploys and equipment associated with a REQUISITIONED operative’s former faction keyword, and you cannot use a REQUISITIONED operative’s former faction rules unless specified on their Inquisitorial Requisition card (it only applies to those REQUISITIONED operatives). Note that with their new faction keyword, REQUISITIONED operatives can interact with the INQUISITORIAL AGENT rules. ⏎ For example, a REQUISITIONED VOX-OPERATOR operative from the DEATH KORPS group would have its DEATH KORPS keyword replaced in all instances on its datacard with INQUISITORIAL AGENT. This allows you to select any other friendly INQUISITORIAL AGENT operative for its Signal unique action. However, the Guardsman Orders faction rule isn’t permitted, so its Relay Orders additional rule would be ignored. It would now also be a valid operative for the INQUISITORIAL AGENT MYSTIC operative’s Scry unique action.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `operatives[1].abilities[2]|text`（Expendable）
   - site.en＝This operative is ignored for your opponent’s kill / elimination op (when it’s incapacitated, and when determining your starting number of operatives). It’s also ignored for victory conditions and scoring VPs if either require operatives to ‘escape’, ‘survive’ or be incapacitated by enemy operatives (if it escapes/survives/is incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.).
   - wahapedia.en＝This operative is ignored for your opponent’s kill/elimination op (when it’s incapacitated, and when determining your starting number of operatives). It’s also ignored for victory conditions and scoring VPs if either require operatives to ‘escape’, ‘survive’ or be incapacitated by enemy operatives (if it escapes/survives/is incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `operatives[4].abilities[0]|text`（No Escape）
   - site.en＝Whenever an enemy operative would perform the Fall Back action while within control range of this operative, you can use this rule. If you do, roll one D6, subtracting 1 from the result if that enemy operative has a higher Wounds stat than this operative, and adding 1 if that enemy operative is wounded: on a 4+, that enemy operative cannot perform that action during that activation / counteraction (the AP spent on it isn’t refunded).
   - wahapedia.en＝Whenever an enemy operative would perform the Fall Back action while within control range of this operative, you can use this rule. If you do, roll one D6, subtracting 1 from the result if that enemy operative has a higher Wounds stat than this operative, and adding 1 if that enemy operative is wounded: on a 4+, that enemy operative cannot perform that action during that activation/counteraction (the AP spent on it isn’t refunded).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `operatives[16].abilities[0]|text`（Adaptive Equipment）
   - site.en＝You can do each of the following once per turning point: One friendly INQUISITORIAL AGENT TEMPESTUS SCION TROOPER operative can perform the Smoke Grenade action. One friendly INQUISITORIAL AGENT TEMPESTUS SCION TROOPER operative can perform the Stun Grenade action. The rules for these actions are found in universal equipment. Performing these actions using this rule doesn’t count towards their action limits (i.e. if you also select those grenades from equipment).
   - wahapedia.en＝You can do each of the following once per turning point: One friendly INQUISITORIAL AGENT TEMPESTUS SCION TROOPER operative can perform the Smoke Grenadeaction. One friendly INQUISITORIAL AGENT TEMPESTUS SCION TROOPER operative can perform the Stun Grenadeaction. The rules for these actions are found in universal equipment. Performing these actions using this rule doesn’t count towards their action limits (i.e. if you also select those grenades from equipment).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
5. [wording] `ploys.firefight[0]|text`（ABSOLUTE AUTHORITY）
   - site.en＝Use this firefight ploy during the battle, when an opponent uses a strategy or firefight ploy (excluding Command Re-roll or one that costs 0CP). Their ploy isn’t used, the CP spent on it is refunded and they cannot use that ploy again during this turning point. This ploy cannot be used to stop the same ploy more than once per battle. If the opponent uses a strategy ploy, this firefight ploy costs 1 additional CP.
   - wahapedia.en＝Use this firefight ploy during the battle, when an opponent uses a strategy or firefight ploy (excluding Command Re-roll or one that costs 0CP). Their ploy isn’t used, the CP spent on it is refunded and they cannot use that ploy again during this turning point. This ploy cannot be used to stop the same ploy more than once per battle. This ploy costs 1 additional CP to use if the opponent’s ploy is a strategy ploy.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### kasrkin（数值 0／规则 0／文本 2／条目 0）

#### 文本不一致（2 处）

1. [wording] `faction_rules[0]|text`（Skill at Arms）
   - site.en＝The Kasrkin go where they are needed. Battle-hardened, uncompromising and equipped with the best weapons available, these elites pursue their objectives with professionalism, hard-won experience and rigid determination. ⏎ STRATEGIC GAMBIT. Select a SKILL AT ARMS for friendly KASRKIN operatives to have until the Ready step of the next Strategy phase. ⏎ Light ’Em Up Establishing overlapping fields of fire as they advance, the Kasrkin react to any enemy movement with a lethal volley of fire. Friendly KASRKIN operatives’ ranged weapons have the Severe weapon rule. ⏎ Strike Fast Kasrkin pride themselves upon their physical fitness and can cover ground swiftly, even when carrying heavy combat gear. Whenever a friendly KASRKIN operative is performing the Reposition action, add 1" to its Move stat. ⏎ Ice In Your Veins All Cadians are subjected to a lifetime of war. Those chosen to join the ranks of the elite Kasrkin are amongst the hardiest. Whenever a friendly KASRKIN operative is fighting or retaliating, or an operative is shooting it, the first time an attack dice inflicts Normal Dmg of 3 or more on this operative during that sequence, that dice inflicts 1 less damage on it. ⏎ For Cadia! All Kasrkin strive to uphold the honour of their dead homeworld. Add 1 to the Atk stat of friendly KASRKIN operatives’ melee weapons (to a maximum of 4). Whenever a friendly KASRKIN operative is fighting, the first time you strike during that sequence, inflict 1 additional damage.
   - wahapedia.en＝STRATEGIC GAMBIT. Select a SKILL AT ARMS for friendly KASRKIN operatives to have until the Ready step of the next Strategy phase. ⏎ Light ’Em Up ⏎ Establishing overlapping fields of fire as they advance, the Kasrkin react to any enemy movement with a lethal volley of fire. ⏎ Friendly KASRKIN operatives’ ranged weapons have the Severe weapon rule. ⏎ Strike Fast ⏎ Kasrkin pride themselves upon their physical fitness and can cover ground swiftly, even when carrying heavy combat gear. ⏎ Whenever a friendly KASRKIN operative is performing the Reposition action, add 1" to its Move stat. ⏎ Ice In Your Veins ⏎ All Cadians are subjected to a lifetime of war. Those chosen to join the ranks of the elite Kasrkin are amongst the hardiest. ⏎ Whenever a friendly KASRKIN operative is fighting or retaliating, or an operative is shooting it, the first time an attack dice inflicts Normal Dmg of 3 or more on this operative during that sequence, that dice inflicts 1 less damage on it. ⏎ For Cadia! ⏎ All Kasrkin strive to uphold the honour of their dead homeworld. ⏎ Add 1 to the Atk stat of friendly KASRKIN operatives’ melee weapons (to a maximum of 4). Whenever a friendly KASRKIN operative is fighting, the first time you strike during that sequence, inflict 1 additional damage.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（Rapid Fire）
   - site.en＝Ruthlessly drilled and murderously efficient, Kasrkin lay down hails of high-powered fire against the foe. ⏎ Each friendly KASRKIN operative that doesn’t perform an action in which it moves during its activation can perform two Shoot actions (excluding Guard) during that activation, but a bolt pistol, hot-shot lasgun or hot-shot laspistol must be selected for both of those actions.
   - wahapedia.en＝Each friendly KASRKIN operative that doesn’t perform an action in which it moves during its activation can perform two Shoot actions (excluding Guard) during that activation, but a bolt pistol, hot-shot lasgun or hot-shot laspistol must be selected for both of those actions.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### kommandos（数值 0／规则 1／文本 3／条目 1）

#### 规则不一致（1 处）

1. [weapon_rules] `operatives[10].weapons[0]|rules`（Scoped big shoota (concealed)）
   - site＝["Devastating 2", "Heavy", "Silent", "Conceal ed Position *"]
   - wahapedia＝["Devastating 2", "Heavy", "Silent", "Concealed Position*"]
   - 裁定：取 wahapedia；依据：同上：官方原文规则名 “Concealed Position*” 无内部空格；site 版 “Conceal ed Position *” 为解析断词错误。

#### 文本不一致（3 处）

1. [wording] `faction_rules[0]|text`（Throat Slittas）
   - site.en＝Unusual amongst Orks, Kommandos utilise stealth and misdirection to close in before falling upon the enemy with jagged blades drawn. ⏎ Each friendly KOMMANDO operative (excluding BOMB SQUIG) can perform the Charge action while it has a Conceal order.
   - wahapedia.en＝Each friendly KOMMANDO operative (excluding BOMB SQUIG) can perform the Charge action while it has a Conceal order.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `operatives[0].abilities[0]|text`（GET IT DUN!）
   - site.en＝SUPPORT. Select one other friendly KOMMANDO operative (excluding BOMB SQUIG) visible to and within 6" of this operative. Until the end of that operative’s next activation, add 1 to its APL stat. This operative cannot perform this action while within control range of an enemy operative, or while counteract ing.
   - wahapedia.en＝SUPPORT. Select one other friendly KOMMANDO operative (excluding BOMB SQUIG) visible to and within 6" of this operative. Until the end of that operative’s next activation, add 1 to its APL stat. This operative cannot perform this action while within control range of an enemy operative, or while counteracting.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `operatives[1].abilities[3]|text`（Expendable）
   - site.en＝This operative is ignored for your opponent’s kill/ elimination op (when it’s incapacitated, and when determining your starting number of operatives). It’s also ignored for victory conditions and scoring VPs if either require operatives to ‘ escape ’, ‘survive’ or be incapacitated by enemy operatives (if it escapes/survives/is incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.).
   - wahapedia.en＝This operative is ignored for your opponent’s kill/ elimination op (when it’s incapacitated, and when determining your starting number of operatives). It’s also ignored for victory conditions and scoring VPs if either require operatives to ‘escape’, ‘survive’ or be incapacitated by enemy operatives (if it escapes/survives/is incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。

#### 条目差异（1 处）

1. [missing_waha] `operatives[4].abilities[0]`
   - 仅 site 有：
   - 判定：wahapedia 缺该条目；合并以 site 为准。


### legion-of-the-damned（数值 0／规则 0／文本 3／条目 1）

#### 文本不一致（3 处）

1. [wording] `faction_rules[0]|text`（Arrive in Time of Need）
   - site.en＝The Legion of the Damned are said to appear as if materialising from thin air when the Imperium’s citizens and soldiers find themselves in greatest peril. ⏎ When setting up a LEGION OF THE DAMNED kill team before the battle, one friendly LEGION OF THE DAMNED SERGEANT operative and one other friendly LEGION OF THE DAMNED operative must be set up as normal. All other friendly LEGION OF THE DAMNED operatives must be set up in reserve: place them to one side instead of in the killzone. ⏎ As a STRATEGIC GAMBIT in the first, second and third turning points, place two of your Manifestation markers wholly within your manifestation range. Your manifestation range is a number of inches horizontally from your drop zone equal to twice the turning point number. ⏎ In the Firefight phase, friendly LEGION OF THE DAMNED operatives in reserve are activated as normal, but they cannot do so until there are no other friendly operatives in the killzone eligible to be activated. Whenever you activate such an operative in reserve, it materialises. To do so, set it up in the killzone in a location it can be placed as follows (it’s no longer in reserve): ⏎ - Wholly within your manifestation range and contesting one of your Manifestation markers, or wholly within your drop zone. ⏎ - If it’s set up outside your drop zone or within control range of an enemy operative, give it an Engage order; otherwise, give it an order of your choice. ⏎ The operative is treated as performing the Reposition action (spend the AP accordingly). Then, remove one of your Manifestation markers (it must be the one within that operative’s control range, unless that operative was set up wholly within your drop zone), then continue its activation as normal. ⏎ You cannot set up more than two operatives per turning point as a result of this rule, and once you have done so expend all other friendly LEGION OF THE DAMNED operatives in reserve.
   - wahapedia.en＝When setting up a LEGION OF THE DAMNED kill team before the battle, one friendly LEGION OF THE DAMNED SERGEANT operative and one other friendly LEGION OF THE DAMNED operative must be set up as normal. All other friendly LEGION OF THE DAMNED operatives must be set up in reserve: place them to one side instead of in the killzone. ⏎ As a STRATEGIC GAMBIT in the first, second and third turning points, place two of your Manifestation markers wholly within your manifestation range. Your manifestation range is a number of inches horizontally from your drop zone equal to twice the turning point number. ⏎ In the Firefight phase, friendly LEGION OF THE DAMNED operatives in reserve are activated as normal, but they cannot do so until there are no other friendly operatives in the killzone eligible to be activated. Whenever you activate such an operative in reserve, it materialises. To do so, set it up in the killzone in a location it can be placed as follows (it’s no longer in reserve): ⏎ Wholly within your manifestation range and contesting one of your Manifestation markers, or wholly within your drop zone. ⏎ If it’s set up outside your drop zone or within control range of an enemy operative, give it an Engage order; otherwise, give it an order of your choice. ⏎ The operative is treated as performing the Reposition action (spend the AP accordingly). Then, remove one of your Manifestation markers (it must be the one within that operative’s control range, unless that operative was set up wholly within your drop zone), then continue its activation as normal. ⏎ You cannot set up more than two operatives per turning point as a result of this rule, and once you have done so expend all other friendly LEGION OF THE DAMNED operatives in reserve.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（Pyromortis）
   - site.en＝When the Legion of the Damned manifest, they do so wreathed in sulphurous witchfire. For as long as they remain within the bounds of reality, their hatred burns brighter and brighter until they become little more than pillars of hellfire. ⏎ Each friendly LEGION OF THE DAMNED operative has a PYROMORTIS level. The level is equal to the turning point number (to a maximum of 4). Each friendly LEGION OF THE DAMNED operative has additional rules determined by their PYROMORTIS level. These are cumulative, so if a friendly operative has a PYROMORTIS level of 3, it has the additional rules for levels 1 and 2 as well. A friendly LEGION OF THE DAMNED operative’s PYROMORTIS level cannot be higher than 4, and it cannot be increased by more than 1 higher than the turning point number. ⏎ PYROMORTIS LEVEL ADDITIONAL RULES 1 None. 2 This operative’s APL stat becomes 3 (any current and future changes are applied to this new stat). This operative can counteract regardless of its order. 3 During this operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions, a bolt pistol or boltgun must be selected for at least one of them. 4 Add 1 to both Dmg stats of this operative’s weapons. At the end of each activation / counteraction, if this operative incapacitated one or more operatives, it takes a dematerialise test. To do so, roll one D3 for each enemy operative it incapacitated during that activation / counteraction. If any result is a 1, do the following in order: PSYCHIC. Inflict D3 damage on each enemy operative visible to and within 2" of this operative (roll separately for each). Incapacitate this operative.
   - wahapedia.en＝Each friendly LEGION OF THE DAMNED operative has a PYROMORTIS level. The level is equal to the turning point number (to a maximum of 4). Each friendly LEGION OF THE DAMNED operative has additional rules determined by their PYROMORTIS level. These are cumulative, so if a friendly operative has a PYROMORTIS level of 3, it has the additional rules for levels 1 and 2 as well. A friendly LEGION OF THE DAMNED operative’s PYROMORTIS level cannot be higher than 4, and it cannot be increased by more than 1 higher than the turning point number. ⏎ PYROMORTIS ⏎ LEVEL ⏎ ADDITIONAL RULES ⏎ 1 ⏎ None. ⏎ 2 ⏎ This operative’s APL stat becomes 3 (any current and future changes are applied to this new stat). ⏎ This operative can counteract regardless of its order. ⏎ 3 ⏎ During this operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions, a bolt pistol or boltgun must be selected for at least one of them. ⏎ 4 ⏎ Add 1 to both Dmg stats of this operative’s weapons. ⏎ At the end of each activation/counteraction, if this operative incapacitated one or more operatives, it takes a dematerialise test. To do so, roll one D3 for each enemy operative it incapacitated during that activation/counteraction. If any result is a 1, do the following in order:PSYCHIC. Inflict D3 damage on each enemy operative visible to and within 2" of this operative (roll separately for each). ⏎ Incapacitate this operative.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `operatives[4].abilities[0]|text`（Flaming Vengeance）
   - site.en＝When this operative materialises, you can do one of the following: This operative is treated as performing the Dash action instead of the Reposition action, taking precedence over the normal Arrive in Time of Need rules. Increase this operative’s PYROMORTIS level by 1 until the end of that activation.
   - wahapedia.en＝When this operative materialises, you can do one of the following:This operative is treated as performing the Dash action instead of the Reposition action, taking precedence over the normal Arrive in Time of Need rules. Increase this operative’s PYROMORTIS level by 1 until the end of that activation.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。

#### 条目差异（1 处）

1. [missing_waha] `operatives[3].abilities[1]`
   - 仅 site 有：
   - 判定：wahapedia 缺该条目；合并以 site 为准。


### legionary（数值 0／规则 0／文本 4／条目 0）

#### 文本不一致（4 处）

1. [wording] `equipment.faction[1]|text`（MALEFIC BLADES）
   - site.en＝Friendly LEGIONARY operatives have the following melee weapon for the battle: Malefic blade NAME ATK HIT DMG Malefic blade 5 3+ 3/4
   - wahapedia.en＝Friendly LEGIONARY operatives have the following melee weapon: Malefic blade NAME ATK HIT DMG Malefic blade 5 3+ 3/4
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[0]|text`（Marks of Chaos）
   - site.en＝By making dark pacts with the Ruinous Powers, Legionaries may increase their own might. Yet such bargains rarely come without a cost. ⏎ Whenever you select a LEGIONARY operative for the battle, you must select one of the following keywords for it to have for that battle: KHORNE, NURGLE, SLAANESH, TZEENTCH, UNDIVIDED. Each operative’s keyword can be different, but a BALEFIRE ACOLYTE operative cannot have the KHORNE keyword. ⏎ Friendly LEGIONARY operatives have an additional rule determined by this keyword. In addition, LEGIONARY ploys have additional benefits for operatives with the relevant keyword. ⏎ KHORNE Wrathful Onslaught This operative’s melee weapons have the Severe weapon rule. ⏎ NURGLE Disgusting Vigour Whenever Normal Dmg of 3 or more is inflicted on this operative, roll one D6: on a 5+, subtract 1 from that inflicted damage. ⏎ SLAANESH Unnatural Agility Add 1" to this operative’s Move stat. ⏎ TZEENTCH Empyreal Guidance This operative’s ranged weapons have the Severe weapon rule. ⏎ UNDIVIDED Vicious Reavers Whenever this operative is shooting against, fighting against or retaliating against an enemy operative within 6" of it, this operative’s weapons have the Ceaseless weapon rule.
   - wahapedia.en＝Whenever you select a LEGIONARY operative for the battle, you must select one of the following keywords for it to have for that battle: KHORNE, NURGLE, SLAANESH, TZEENTCH, UNDIVIDED. Each operative’s keyword can be different, but a BALEFIRE ACOLYTE operative cannot have the KHORNE keyword. ⏎ Friendly LEGIONARY operatives have an additional rule determined by this keyword. In addition, LEGIONARY ploys have additional benefits for operatives with the relevant keyword. ⏎ KHORNE ⏎ Wrathful Onslaught ⏎ This operative’s melee weapons have the Severe weapon rule. ⏎ NURGLE ⏎ Disgusting Vigour ⏎ Whenever Normal Dmg of 3 or more is inflicted on this operative, roll one D6: on a 5+, subtract 1 from that inflicted damage. ⏎ SLAANESH ⏎ Unnatural Agility ⏎ Add 1" to this operative’s Move stat. ⏎ TZEENTCH ⏎ Empyreal Guidance ⏎ This operative’s ranged weapons have the Severe weapon rule. ⏎ UNDIVIDED ⏎ Vicious Reavers ⏎ Whenever this operative is shooting against, fighting against or retaliating against an enemy operative within 6" of it, this operative’s weapons have the Ceaseless weapon rule.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[1]|text`（Astartes）
   - site.en＝These genetically modified superhumans are made for one purpose: war. ⏎ During each friendly LEGIONARY operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions, a bolt pistol, boltgun or tainted bolt pistol must be selected for at least one of them. ⏎ Each friendly LEGIONARY operative can counteract regardless of its order.
   - wahapedia.en＝During each friendly LEGIONARY operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions, a bolt pistol, boltgun or tainted bolt pistol must be selected for at least one of them. ⏎ Each friendly LEGIONARY operative can counteract regardless of its order.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `operatives[1].abilities[0]|text`（Daemonic Aura）
   - site.en＝Whenever an enemy operative performs the Fall Back action while within control range of this operative, you can use this rule. If you do, roll one D6: on a 3+, that enemy operative cannot perform that action during that activation / counteraction (the AP spent on it is refunded).
   - wahapedia.en＝Whenever an enemy operative performs the Fall Back action while within control range of this operative, you can use this rule. If you do, roll one D6: on a 3+, that enemy operative cannot perform that action during that activation/counteraction (the AP spent on it is refunded).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### mandrakes（数值 0／规则 0／文本 7／条目 0）

#### 文本不一致（7 处）

1. [wording] `equipment.faction[0]|text`（CHAIN SNARE）
   - site.en＝Whenever an enemy operative would perform the Fall Back action while within control range of a friendly MANDRAKE operative, if no other enemy operatives are within that friendly operative’s control range, you can use this rule. If you do, roll two D6, or one D6 if that enemy operative has a higher Wounds stat than that friendly operative. If any result is a 4+, that enemy operative cannot perform that action during that activation / counteraction (no AP are spent on it), and you cannot use this rule again during this turning point.
   - wahapedia.en＝Whenever an enemy operative would perform the Fall Back action while within control range of a friendly MANDRAKE operative, if no other enemy operatives are within that friendly operative’s control range, you can use this rule. If you do, roll two D6, or one D6 if that enemy operative has a higher Wounds stat than that friendly operative. If any result is a 4+, that enemy operative cannot perform that action during that activation/counteraction (no AP are spent on it), and you cannot use this rule again during this turning point.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[0]|text`（Soulstrike）
   - site.en＝The balefire hurled by the Mandrakes burns cold and fierce, fed by the tinder of their victim’s life force and animus. Conventional armour offers little protection against this insidious force. ⏎ Some weapons in this team’s rules have the Soulstrike weapon rule below. ⏎ * Soulstrike: Successful defence dice are determined differently. Each result that’s equal to or less than the target’s APL stat is a success and is retained. Each result that’s higher than the target’s APL stat is a fail and is discarded. Each result of 1 is always a critical success. Each other success is a normal success. Each result of 6 is always a fail. ⏎ Designer’s Note: Many of this kill team’s rules refer to an enemy operative’s APL stat. This would be the APL stat at the time the rule takes effect (i.e. including changes). For these rules, treat operatives without an APL stat, such as NEMESIS operatives, as having APL 4.
   - wahapedia.en＝Some weapons in this team’s rules have the Soulstrike weapon rule below. ⏎ *Soulstrike: Successful defence dice are determined differently. Each result that’s equal to or less than the target’s APL stat is a success and is retained. Each result that’s higher than the target’s APL stat is a fail and is discarded. Each result of 1 is always a critical success. Each other success is a normal success. Each result of 6 is always a fail. ⏎ Designer’s Note: Many of this kill team’s rules refer to an enemy operative’s APL stat. This would be the APL stat at the time the rule takes effect (i.e. including changes). If the operative doesn’t have an APL stat (e.g. NEMESIS operatives), treat its APL stat as 4 for the purposes of these rules.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[1]|text`（Shadow Passage）
   - site.en＝Mandrakes can slip into the slightest patch of shadow as if vanishing into dark waters, only to crawl forth from another patch of gloom as though the intervening distance doesn’t exist. This sinister ability allows them to bypass sentries and defences unseen, and to pounce upon their victims from unexpected quarters. ⏎ Once per turning point, one friendly MANDRAKE operative WITHIN SHADOW can use a SHADOW PASSAGE when it performs the Reposition action. If it does, don’t move it. Instead, remove it from the killzone and set it back up WITHIN SHADOW in a location it can be placed. When you set it back up, it cannot: ⏎ - Be within control range of an enemy operative. ⏎ - Be a valid target for an enemy operative. ⏎ - Perform the Shoot or Fight action until the start of the next turning point.
   - wahapedia.en＝Once per turning point, one friendly MANDRAKE operative WITHIN SHADOW can use a SHADOW PASSAGE when it performs the Reposition action. If it does, don’t move it. Instead, remove it from the killzone and set it back up WITHIN SHADOW in a location it can be placed. When you set it back up, it cannot: ⏎ Be within control range of an enemy operative. ⏎ Be a valid target for an enemy operative. ⏎ Perform the Shoot or Fight action until the start of the next turning point.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `faction_rules[2]|text`（Umbral Entities）
   - site.en＝The Mandrakes’ physical forms shift and shudder like shadows smothering the last light of a guttering torch. Those rare survivors of their attacks describe the Mandrakes blending with the encroaching darkness, or even vanishing from sight altogether, confounding the increasingly panicked aim of their prey as they flitter ever closer. ⏎ Whenever an operative is shooting a friendly MANDRAKE operative, ignore the Piercing weapon rule. Whenever a friendly MANDRAKE operative is WITHIN SHADOW, improve its Save stat by 1.
   - wahapedia.en＝Whenever an operative is shooting a friendly MANDRAKE operative, ignore the Piercing weapon rule. Whenever a friendly MANDRAKE operative is WITHIN SHADOW, improve its Save stat by 1.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
5. [wording] `faction_rules[3]|text`（Within Shadow）
   - site.en＝Mandrakes are creatures of shadow, using the darkness to conceal their movements and close in upon their unsuspecting prey. ⏎ An operative is WITHIN SHADOW if any of the following are true: ⏎ - It’s within 1" of Heavy terrain that’s not lower than it. ⏎ - Any part of its base is underneath Vantage terrain. ⏎ - A Shadow Portal marker is within its control range (see SHADEWEAVER).
   - wahapedia.en＝An operative is WITHIN SHADOW if any of the following are true: ⏎ It’s within 1" of Heavy terrain that’s not lower than it. ⏎ Any part of its base is underneath Vantage terrain. ⏎ A Shadow Portal marker is within its control range (see SHADEWEAVER).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
6. [wording] `operatives[4].abilities[0]|text`（Shadow Portal）
   - site.en＝Whenever this operative performs the Reposition action using a SHADOW PASSAGE, you can use this rule. If you do, remove your Shadow Portal markers from the killzone (if any), then place one of your Shadow Portal markers within this operative’s control range before it’s removed and one within its control range after it’s set up. Each friendly MANDRAKE operative can use a SHADOW PASSAGE each turning point (taking precedence over one operative once per turning point) if one of your Shadow Portal markers is within that operative’s control range when it’s removed, and the other is when it’s set up. Note that friendly operatives can do so even if this operative has been incapacitated, and doing so doesn’t prevent one operative from using a SHADOW PASSAGE in the normal manner.
   - wahapedia.en＝Whenever this operative performs the Reposition action using a SHADOW PASSAGE, you can use this rule. If you do, remove your Shadow Portal markers from the killzone (if any), then place one of your Shadow Portal markers within this operative’s control range before it’s removed and one within its control range after it’s set up. Each friendly MANDRAKE operative can use a SHADOW PASSAGE each turning point (this takes precedence over one operative once per turning point) if one of your Shadow Portal markers is within that operative’s control range when it’s removed, and the other is when it’s set up. Note that friendly operatives can do so even if this operative has been incapacitated, and doing so doesn’t prevent one operative from using a SHADOW PASSAGE in the normal manner.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
7. [wording] `ploys.firefight[3]|text`（SHADOW’S BITE）
   - site.en＝Use this fire fight ploy when an enemy operative performs the Fight action during an activation in which it performed the Charge action, and selects a friendly MANDRAKE operative WITHIN SHADOW to fight against. In the Resolve Attack Dice step of that sequence, you resolve the first attack dice (i.e. defender instead of attacker).
   - wahapedia.en＝Use this firefight ploy when an enemy operative performs the Fight action during an activation in which it performed the Charge action, and selects a friendly MANDRAKE operative WITHIN SHADOW to fight against. In the Resolve Attack Dice step of that sequence, you resolve the first attack dice (i.e. defender instead of attacker).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### murderwing（数值 0／规则 0／文本 9／条目 0）

#### 文本不一致（9 处）

1. [wording] `equipment.faction[0]|text`（BLADEFINS）
   - site.en＝Friendly MURDERWING operatives can perform the following unique action: SLICE FROM ABOVE 1AP BOOST action. Inflict D3+1 damage on one enemy operative within this operative’s BOOST ZONE. An operative cannot perform this action normally. Instead it performs this action during the Fall Back or Reposition action after setting up from a BOOST.
   - wahapedia.en＝Friendly MURDERWING operatives can perform the following unique action: SLICE FROM ABOVE1AP BOOST action. Inflict D3+1 damage on one enemy operative within this operative’s BOOST ZONE. An operative cannot perform this action normally. Instead it performs this action during the Fall Back or Reposition action after setting up from a BOOST.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `equipment.faction[1]|text`（CLAWED ARMOUR）
   - site.en＝Friendly MURDERWING operatives can perform the following unique action: CLAWED CHARGE 0AP BOOST action. Inflict 1 damage on one enemy operative within this operative’s control range, then the Charge action ends. An operative cannot perform this action normally. Instead, it performs this action during the Charge action after setting up from a BOOST.
   - wahapedia.en＝Friendly MURDERWING operatives can perform the following unique action: CLAWED CHARGE0AP BOOST action. Inflict 1 damage on one enemy operative within this operative’s control range, then the Charge action ends. An operative cannot perform this action normally. Instead, it performs this action during the Charge action after setting up from a BOOST.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `equipment.faction[3]|text`（VOX-CASTERS）
   - site.en＝Friendly MURDERWING operatives can perform the following unique action: VOX-CRY 1AP Each enemy operative within 2" of this operative takes a stun test. For an operative to take a stun test, roll one D6: on a 3+, subtract 1 from its APL stat until the end of its next activation. An operative cannot perform this action while it has a Conceal order.
   - wahapedia.en＝Friendly MURDERWING operatives can perform the following unique action: VOX-CRY1AP Each enemy operative within 2" of this operative takes a stun test. For an operative to take a stun test, roll one D6: on a 3+, subtract 1 from its APL stat until the end of its next activation. An operative cannot perform this action while it has a Conceal order.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `faction_rules[0]|text`（Jump Pack）
   - site.en＝Armour-mounted propulsion systems enable these warriors to traverse the battlefield in bounding, jetassisted leaps. ⏎ Whenever a friendly MURDERWING operative is performing the Charge, Fall Back or Reposition action during its activation, at the start of any straight-line increment, as long as no part of its base is underneath Vantage terrain, it can do a BOOST for that increment. If it does, don’t move it for that increment. Instead, remove it from the killzone and set it back up wholly within x" horizontally of its original location. X is a distance of your choice (rounded up to the nearest inch, as per the Reposition action), but it’s added to the total move distance used for that action (in other words, move plus BOOST cannot exceed the action’s move allowance). If it would BOOST during the Charge action, its move allowance cannot exceed 7". ⏎ That operative must be set up in a location it can be placed and cannot be set up with any part of its base underneath Vantage terrain. In addition, unless it’s the Charge action, it cannot be set up within control range of an enemy operative. It can continue moving after a BOOST if it has any move distance remaining and the action allows it. ⏎ In a killzone that uses the close quarters rules, e.g. Killzone: Tomb World, the x" cannot be measured over or through Wall terrain, and that operative cannot be set up on the other side of an access point – in other words, it cannot BOOST through an open hatchway ⏎ In this example, the MURDERWING operative (A) does a BOOST for the second increment of movement. It moves as normal during the first and third increments, as it cannot BOOST from or to a location underneath Vantage terrain.
   - wahapedia.en＝Whenever a friendly MURDERWING operative is performing the Charge, Fall Back or Reposition action during its activation, at the start of any straight-line increment, as long as no part of its base is underneath Vantage terrain, it can do a BOOST for that increment. If it does, don’t move it for that increment. Instead, remove it from the killzone and set it back up wholly within x" horizontally of its original location. X is a distance of your choice (rounded up to the nearest inch, as per the Reposition action), but it’s added to the total move distance used for that action (in other words, move plus BOOST cannot exceed the action’s move allowance). If it would BOOST during the Charge action, its move allowance cannot be higher than 7". ⏎ That operative must be set up in a location it can be placed and cannot be set up with any part of its base underneath Vantage terrain. In addition, unless it’s the Charge action, it cannot be set up within control range of an enemy operative. It can continue moving after a BOOST if it has any move distance remaining and the action allows it. ⏎ In a killzone that uses the close quarters rules, e.g. Killzone: Tomb World, the x" cannot be measured over or through Wall terrain, and that operative cannot be set up on the other side of an access point – in other words, it cannot BOOST through an open hatchway ⏎ In this example, the MURDERWING operative (A) does a BOOST for the second increment of movement. It moves as normal during the first and third increments, as it cannot BOOST from or to a location underneath Vantage terrain.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
5. [wording] `faction_rules[1]|text`（Boost Actions）
   - site.en＝Murderwings are experts in aerial combat, lashing out at flailing prey as they soar overhead on columns of flame. ⏎ Some actions are known as BOOST actions. These are actions performed during other actions when a BOOST is used. Each operative cannot perform more than one BOOST action per activation. ⏎ Most BOOST actions affect enemy operatives within a friendly MURDERWING operative’s BOOST ZONE. This is the horizontal area between a friendly MURDERWING operative’s current location and the location from which it used BOOST. A marker the same size as the operative’s base can be temporarily placed to help determine this. Enemy operatives with any part of their base underneath Vantage terrain are not within friendly MURDERWING operatives’ BOOST ZONE s. ⏎ In this example, the top operative (C) is within the MURDERWING operative’s (A) BOOST ZONE. The bottom operative (B) is not, as its base is underneath Vantage terrain.
   - wahapedia.en＝Some actions are known as BOOST actions. These are actions performed during other actions when a BOOST is used. Each operative cannot perform more than one BOOST action per activation. ⏎ Most BOOST actions affect enemy operatives within a friendly MURDERWING operative’s BOOST ZONE. This is the horizontal area between a friendly MURDERWING operative’s current location and the location from which it used BOOST. A marker the same size as the operative’s base can be temporarily placed to help determine this. Enemy operatives with any part of their base underneath Vantage terrain are not within friendly MURDERWING operatives’ BOOST ZONEs. ⏎ In this example, the top operative (C) is within the MURDERWING operative’s (A) BOOST ZONE. The bottom operative (B) is not, as its base is underneath Vantage terrain.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
6. [wording] `faction_rules[2]|text`（Astartes）
   - site.en＝Murderwings are experts in aerial combat, lashing out at flailing prey as they soar overhead on columns of flame. ⏎ During each friendly MURDERWING operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions, a bolt pistol must be selected for at least one of them. ⏎ Each friendly MURDERWING operative can counteract regardless of its order.
   - wahapedia.en＝During each friendly MURDERWING operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions, a bolt pistol must be selected for at least one of them. ⏎ Each friendly MURDERWING operative can counteract regardless of its order.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
7. [wording] `operatives[4].abilities[0]|text`（Pinned Prey）
   - site.en＝Whenever an enemy operative would perform the Fall Back action while within control range of this operative, if no other enemy operatives are within this operative’s control range, you can use this rule. If you do, roll two D6, or one D6 if that enemy operative has a higher Wounds stat than this operative. If any result is a 4+, that enemy operative cannot perform that action during that activation / counteraction (no AP are spent on it).
   - wahapedia.en＝Whenever an enemy operative would perform the Fall Back action while within control range of this operative, if no other enemy operatives are within this operative’s control range, you can use this rule. If you do, roll two D6, or one D6 if that enemy operative has a higher Wounds stat than this operative. If any result is a 4+, that enemy operative cannot perform that action during that activation/counteraction (no AP are spent on it).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
8. [wording] `ploys.firefight[1]|text`（MURDEROUS DESCENT）
   - site.en＝Use this firefight ploy when an enemy operative ends the Charge, Dash, Fall Back or Reposition action within 3" horizontally and more than 2" lower than a friendly MURDERWING operative (or in close quarters, within 2" and that enemy operative must be in a different room to where it started that action). Interrupt that enemy operative’s activation / counteraction and immediately perform a free Charge action with that friendly operative. It must end that action within control range of that enemy operative. If this isn’t possible, the interruption is cancelled and this rule hasn’t been used.
   - wahapedia.en＝Use this firefight ploy when an enemy operative ends the Charge, Dash, Fall Back or Reposition action within 3" horizontally and more than 2" lower than a friendly MURDERWING operative (or in close quarters, within 2" and that enemy operative must be in a different room to where it started that action). Interrupt that enemy operative’s activation/counteraction and immediately perform a free Charge action with that friendly operative. It must end that action within control range of that enemy operative. If this isn’t possible, the interruption is cancelled and this rule hasn’t been used.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
9. [wording] `ploys.strategy[1]|text`（CULL THE WEAK）
   - site.en＝Whenever a friendly MURDERWING operative is shooting or fighting, its weapons have the Punishing weapon rule if any of the following are true for the operative that friendly operative is shooting or fighting against: It’s at least 2" lower than that friendly operative. Its APL stat is less than normal. It was wounded at the start of the activation / counteraction.
   - wahapedia.en＝Whenever a friendly MURDERWING operative is shooting or fighting, its weapons have the Punishing weapon rule if any of the following are true for the operative that friendly operative is shooting or fighting against: It’s at least 2" lower than that friendly operative. Its APL stat is less than normal. It was wounded at the start of the activation/counteraction.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### nemesis-claw（数值 0／规则 0／文本 6／条目 1）

#### 文本不一致（6 处）

1. [wording] `equipment.faction[1]|text`（CHAIN SNARE）
   - site.en＝Whenever an enemy operative would perform the Fall Back action while within control range of a friendly NEMESIS CLAW operative, if no other enemy operatives are within that friendly operative’s control range, you can use this rule. If you do, roll two D6, or one D6 if that enemy operative has a higher Wounds stat than that friendly operative. If any result is a 4+, that enemy operative cannot perform that action during that activation / counteraction (no AP are spent on it), and you cannot use this rule again during this turning point.
   - wahapedia.en＝Whenever an enemy operative would perform the Fall Back action while within control range of a friendly NEMESIS CLAW operative, if no other enemy operatives are within that friendly operative’s control range, you can use this rule. If you do, roll two D6, or one D6 if that enemy operative has a higher Wounds stat than that friendly operative. If any result is a 4+, that enemy operative cannot perform that action during that activation/counteraction (no AP are spent on it), and you cannot use this rule again during this turning point.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `equipment.faction[2]|text`（GRISLY TROPHY）
   - site.en＝Once per battle, when a friendly NEMESIS CLAW operative incapacitates an enemy operative within 2" of it, you can use this rule. If you do, that friendly operative gains one of your Grisly Trophy tokens (if it doesn’t al ready have one). Whenever a friendly NEMESIS CLAW operative that has one of your Grisly Trophy tokens is visible to and within 2" of an enemy operative, subtract 1 from the Atk stat of that enemy operative’s weapons.
   - wahapedia.en＝Once per battle, when a friendly NEMESIS CLAW operative incapacitates an enemy operative within 2" of it, you can use this rule. If you do, that friendly operative gains one of your Grisly Trophy tokens (if it doesn’t already have one). Whenever a friendly NEMESIS CLAW operative that has one of your Grisly Trophy tokens is visible to and within 2" of an enemy operative, subtract 1 from the Atk stat of that enemy operative’s weapons.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[0]|text`（Astartes）
   - site.en＝These genetically modified superhumans are made for one purpose: war. ⏎ During each friendly NEMESIS CLAW operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions, a bolt pistol, boltgun or scoped bolt pistol must be selected for at least one of them. ⏎ Each friendly NEMESIS CLAW operative can counteract regardless of its order.
   - wahapedia.en＝During each friendly NEMESIS CLAW operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions, a bolt pistol, boltgun or scoped bolt pistol must be selected for at least one of them. ⏎ Each friendly NEMESIS CLAW operative can counteract regardless of its order.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `faction_rules[1]|text`（In Midnight Clad）
   - site.en＝Night Lords are one with the darkness, employing it as an ally and a weapon. ⏎ Whenever an enemy operative is shooting a friendly NEMESIS CLAW operative, that friendly operative is obscured if both of the following are true: ⏎ - It’s more than 8" from enemy operatives it’s visible to. ⏎ - It’s within 1" of Heavy terrain that’s not lower than it, or any part of its base is underneath Vantage terrain.
   - wahapedia.en＝Whenever an enemy operative is shooting a friendly NEMESIS CLAW operative, that friendly operative is obscured if both of the following are true: ⏎ It’s more than 8" from enemy operatives it’s visible to. ⏎ It’s within 1" of Heavy terrain that’s not lower than it, or any part of its base is underneath Vantage terrain.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
5. [wording] `operatives[1].abilities[1]|text`（POISON OBJECTIVE）
   - site.en＝Select one objective marker this operative controls to gain one of your Terrorchem tokens. It cannot be an objective marker within control range of an enemy operative, or one that already has one of your Terrorchem tokens. The first time an enemy operative that doesn’t have one of your Terrorchem tokens contests that objective marker, that operative gains that Terrorchem token, then inflict 2D3 damage on it (if it’s during an action, at the end of that action). This operative cannot perform this action while within control range of an enemy operative.
   - wahapedia.en＝Whenever an operative that has one of your Terrorchem tokens is activated, inflict D3 damage on it. POISON OBJECTIVE1AP Select one objective marker this operative controls to gain one of your Terrorchem tokens. It cannot be an objective marker within control range of an enemy operative, or one that already has one of your Terrorchem tokens. The first time an enemy operative that doesn’t have one of your Terrorchem tokens contests that objective marker, that operative gains that Terrorchem token, then inflict 2D3 damage on it (if it’s during an action, at the end of that action). This operative cannot perform this action while within control range of an enemy operative.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
6. [wording] `ploys.strategy[3]|text`（RETURN TO DARKNESS）
   - site.en＝One friendly NEMESIS CLAW operative can immediately perform a free Fall Back or Reposition action, but it must end that move with Heavy terrain within its control range, or any part of its base underneath Vantage terrain. In addition, it cannot move more than 4" during that action and it cannot end that move closer to enemy operatives (in a killzone that uses the close quarters rules, e.g. Killzone: Tomb World, ignore Wall terrain when determining this).
   - wahapedia.en＝One friendly NEMESIS CLAW operative can immediately perform a free Fall Back or Reposition action, but it must end that move with Heavy terrain within its control range, or any part of its base underneath Vantage terrain. In addition, it cannot move more than 4" during that action and it cannot end that move closer to enemy operatives (in a killzone that uses the close quarters rules, e.g. Killzone: Gallowdark, ignore Wall terrain when determining this).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。

#### 条目差异（1 处）

1. [missing_site] `operatives[0].abilities[waha:0]`（PREMONITION）
   - 仅 wahapedia 有：PREMONITION
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。


### nobz-mob（数值 0／规则 0／文本 6／条目 0）

#### 文本不一致（6 处）

1. [wording] `equipment.faction[2]|text`（MEK SPESHUL）
   - site.en＝Once per turning point, when a friendly NOBZ MOB operative performs the Shoot action and you select a shoota weapon (excluding kustom big shoota) or slugga, you can use this rule. If you do: Until the end of that action, add 1 to both Dmg stats of that weapon. For each attack dice you discard as a fail, inflict 1 damage on that operative at the end of that action. You cannot use this rule when repeating a shooting sequence using the GUN GROT operative’s Let Me Try Dat One! rule.
   - wahapedia.en＝Once per turning point, when a friendly NOBZ MOB operative performs the Shoot action and you select a shoota weapon (excluding kustom big shoota) or slugga, you can use this rule. If you do:Until the end of that action, add 1 to both Dmg stats of that weapon. For each attack dice you discard as a fail, inflict 1 damage on that operative at the end of that action. You cannot use this rule when repeating a shooting sequence using the GUN GROT operative’s Let Me Try Dat One! rule.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[0]|text`（Might Makes Right）
   - site.en＝This crude philosophy underpins Ork society, and Ork Nobz embody it. Having risen to the top through strength and victory, they will meet all challenges head-on to prove they are tougher than all, with only their Warboss mightier. ⏎ Each friendly NOBZ MOB operative (excluding GROT) can perform two Fight actions during each of their activations. ⏎ Whenever damage would be inflicted on a friendly NOBZ MOB operative (excluding GROT), or when you collect your attack or defence dice for it, you can do each of the following: ⏎ - If it has a Conceal order, you can change it to Engage. ⏎ - It can gain one of your Riled tokens (if it doesn’t already have one). ⏎ Whenever damage is inflicted on a friendly NOBZ MOB operative that has an Engage order (excluding from the Devastating weapon rule and Critical Dmg from an attack dice), you can remove its Riled token to ignore D6 of that damage. ⏎ Whenever a friendly NOBZ MOB operative that has an Engage order is fighting or retaliating and you strike, you can remove its Riled token to inflict D3 additional damage. ⏎ An operative cannot gain Riled tokens and have them removed during the same action (or vice versa).
   - wahapedia.en＝Each friendly NOBZ MOB operative (excluding GROT) can perform two Fight actions during each of their activations. ⏎ Whenever damage would be inflicted on a friendly NOBZ MOB operative (excluding GROT), or when you collect your attack or defence dice for it, you can do each of the following: ⏎ If it has a Conceal order, you can change it to Engage. ⏎ It can gain one of your Riled tokens (if it doesn’t already have one). ⏎ Whenever damage is inflicted on a friendly NOBZ MOB operative that has an Engage order (excluding from the Devastating weapon rule and Critical Dmg from an attack dice), you can remove its Riled token to ignore D6 of that damage. ⏎ Whenever a friendly NOBZ MOB operative that has an Engage order is fighting or retaliating and you strike, you can remove its Riled token to inflict D3 additional damage. ⏎ An operative cannot gain Riled tokens and have them removed during the same action (or vice versa).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[1]|text`（Ammo Runt）
   - site.en＝Diminutive and cowardly, Grots supply their Ork bosses with all the additional ammo they need, all the while doing their best to avoid being stomped on or blown up. ⏎ Whenever a friendly NOBZ MOB GROT operative has a Conceal order and is in cover, it cannot be selected as a valid target, taking precedence over all other rules (e.g. Seek, Vantage terrain) except being within 2". ⏎ Whenever a friendly NOBZ MOB operative (excluding GROT) is visible to and within 3" of a friendly NOBZ MOB GROT operative, that first friendly operative can perform two Shoot actions during each of its activations, but a shoota weapon must be selected for at least one of them. ⏎ A shoota weapon is any ranged weapon (or weapon profile) that includes ‘shoota’ in its name, e.g. kustom shoota, kombi-rokkit (shoota), etc. Note that the kombi-rokkit (rokkit) profile is not a shoota weapon.
   - wahapedia.en＝Whenever a friendly NOBZ MOB GROT operative has a Conceal order and is in cover, it cannot be selected as a valid target, taking precedence over all other rules (e.g. Seek, Vantage terrain) except being within 2". ⏎ Whenever a friendly NOBZ MOB operative (excluding GROT) is visible to and within 3" of a friendly NOBZ MOB GROT operative, that first friendly operative can perform two Shoot actions during each of its activations, but a shoota weapon must be selected for at least one of them. ⏎ A shoota weapon is any ranged weapon (or weapon profile) that includes ‘shoota’ in its name, e.g. kustom shoota, kombi-rokkit (shoota), etc. Note that the kombi-rokkit (rokkit) profile is not a shoota weapon.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `operatives[4].abilities[1]|text`（Grab ’Em）
   - site.en＝Whenever an enemy operative would perform the Fall Back action while within control range of this operative, you can use this rule. If you do, roll one D6, adding 1 to the result for each of the following that are true: That enemy operative has a Wounds stat of 8 or less. This operative has inflicted damage on that enemy operative during the battle with its power klaws. On a 4+, that enemy operative cannot perform that action during that activation / counteraction (the AP spent on it isn’t refunded).
   - wahapedia.en＝Whenever an enemy operative would perform the Fall Back action while within control range of this operative, you can use this rule. If you do, roll one D6, adding 1 to the result for each of the following that are true:That enemy operative has a Wounds stat of 8 or less. This operative has inflicted damage on that enemy operative during the battle with its power klaws. On a 4+, that enemy operative cannot perform that action during that activation/counteraction (the AP spent on it isn’t refunded).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
5. [wording] `ploys.strategy[2]|text`（GET STUCK IN）
   - site.en＝One friendly NOBZ MOB operative that has an Engage order (excluding GROT) can immediately perform one of the following free actions: Fight. Hack (HACKA BOSS only). Klobber (KLOBBER BOSS only).
   - wahapedia.en＝One friendly NOBZ MOB operative that has an Engage order (excluding GROT) can immediately perform one of the following free actions:Fight. Hack (HACKA BOSS only). Klobber (KLOBBER BOSS only).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
6. [wording] `ploys.strategy[3]|text`（ORKS IS NEVER BEATEN）
   - site.en＝Whenever an operative is shooting a friendly NOBZ MOB operative (excluding GROT): For each attack dice that’s retained without rolling it during that sequence, you can retain one of your defence dice without rolling as the same kind of success (i.e. normal or critical). Include retained cover saves in this count, and you cannot retain more dice than you collected. For each attack dice that’s re-rolled during that sequence, you can re-roll one of your defence dice. For each failed attack dice that’s retained as a success during that sequence (e.g. as a result of the Punishing weapon rule), you can retain one of your fails as the same kind of success (i.e. normal or critical).
   - wahapedia.en＝Whenever an operative is shooting a friendly NOBZ MOB operative (excluding GROT):For each attack dice that’s retained without rolling it during that sequence, you can retain one of your defence dice without rolling as the same kind of success (i.e. normal or critical). Include retained cover saves in this count, and you cannot retain more dice than you collected. For each attack dice that’s re-rolled during that sequence, you can re-roll one of your defence dice. For each failed attack dice that’s retained as a success during that sequence (e.g. as a result of the Punishing weapon rule), you can retain one of your fails as the same kind of success (i.e. normal or critical).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### novitiates（数值 0／规则 2／文本 2／条目 0）

#### 规则不一致（2 处）

1. [weapon_rules] `operatives[1].weapons[0]|rules`（Condemnor stakethrower）
   - site＝["Devastating 2", "Piercing Crits 1", "Silent", "Anti- PSYKER *"]
   - wahapedia＝["Devastating 2", "Piercing Crits 1", "Silent", "Anti-PSYKER*"]
   - 裁定：取 wahapedia（主会话裁定）；依据：site “Anti- PSYKER *” 是把脚注星号拆成了 “ *”（词中多空格＋星号脱离词尾），该规则不存在带数值的 “Anti-PSYKER 1” 写法，星号为脚注标记；wahapedia “Anti-PSYKER*” 保留了星号。与官方原文已核实的同类 site 星号错误（Concealed Position*、Torrent 0”*）同构。
2. [weapon_rules] `operatives[1].weapons[1]|rules`（Null rod）
   - site＝["Shock", "Anti- PSYKER *"]
   - wahapedia＝["Shock", "Anti-PSYKER*"]
   - 裁定：取 wahapedia（主会话裁定）；依据：同上：site “Anti- PSYKER *” 为脚注星号拆分（“ *”），不存在数值型 “Anti-PSYKER 1” 写法；取 wahapedia “Anti-PSYKER*”。

#### 文本不一致（2 处）

1. [wording] `faction_rules[0]|text`（Acts of Faith）
   - site.en＝Such is the zeal of the Adepta Sororitas that in their presence the Emperor’s divine will is made manifest. ⏎ In the Ready step of each Strategy phase, you gain a number of Faith points equal to half the number of friendly NOVITIATE operatives that haven’t been incapacitated (rounding up). Whenever a friendly NOVITIATE operative is shooting, fighting or retaliating, or an operative is shooting it, in the Roll Attack Dice (or Roll Defence Dice step if an operative is shooting it), you can spend your Faith points to use one ACT OF FAITH. You cannot use more than one ACT OF FAITH per sequence, and their costs and effects are as follows:
   - wahapedia.en＝In the Ready step of each Strategy phase, you gain a number of Faith points equal to half the number of friendly NOVITIATE operatives that haven’t been incapacitated (rounding up). Whenever a friendly NOVITIATE operative is shooting, fighting or retaliating, or an operative is shooting it, in the Roll Attack Dice (or Roll Defence Dice step if an operative is shooting it), you can spend your Faith points to use one ACT OF FAITH. You cannot use more than one ACT OF FAITH per sequence, and their costs and effects are as follows:
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `ploys.firefight[2]|text`（BLINDING AURA）
   - site.en＝Use this firefight ploy when an enemy operative is performing the Shoot action and selects a friendly NOVITIATE operative as the valid target. Until the end of that activation / counteraction, while that friendly operative is more than 2" from that enemy operative, your opponent cannot select it as a valid target. If there are no other valid targets that your opponent can select, that action ends (it’s not cancelled, so that operative has still performed it). Note this ploy has no effect if it’s not the selected operative, e.g. if it’s a secondary target from the Blast weapon rule.
   - wahapedia.en＝Use this firefight ploy when an enemy operative is performing the Shoot action and selects a friendly NOVITIATE operative as the valid target. Until the end of that activation/counteraction, while that friendly operative is more than 2" from that enemy operative, your opponent cannot select it as a valid target. If there are no other valid targets that your opponent can select, that action ends (it’s not cancelled, so that operative has still performed it). Note this ploy has no effect if it’s not the selected operative, e.g. if it’s a secondary target from the Blast weapon rule.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### pathfinders（数值 0／规则 0／文本 5／条目 0）

#### 文本不一致（5 处）

1. [wording] `equipment.faction[2]|text`（PHOTON GRENADE）
   - site.en＝Once per turning point, a friendly PATHFINDER operative that has the Markerlight action on their datacard (excluding DRONE) can perform the following unique action: PHOTON GRENADE 1AP Select one enemy operative visible to this operative and roll one D6: on a 3+, until the end of that operative’s next activation, subtract 2" from its Move stat. An operative cannot perform this action while within control range of an enemy operative.
   - wahapedia.en＝Once per turning point, a friendly PATHFINDER operative that has the Markerlight action on their datacard (excluding DRONE) can perform the following unique action: PHOTON GRENADE1AP Select one enemy operative visible to this operative and roll one D6: on a 3+, until the end of that operative’s next activation, subtract 2" from its Move stat. An operative cannot perform this action while within control range of an enemy operative.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[0]|text`（Markerlights）
   - site.en＝Markerlights are laser targeting systems that feed information to the weapon-mounted scopes and helmet targeting systems of nearby T’au units. ⏎ Some PATHFINDER operatives (indicated on their datacard) can perform the Markerlight unique action:
   - wahapedia.en＝Some PATHFINDER operatives (indicated on their datacard) can perform the Markerlight unique action:
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[1]|text`（MARKERLIGHT 1AP）
   - site.en＝Select one enemy operative visible to this operative. That enemy operative gains one of your Markerlight tokens (to a maximum of five). ⏎ An operative cannot perform this action while within control range of an enemy operative. If an operative (excluding MB3 RECON DRONE) would perform the Shoot action (excluding Guard) and this action during the same activation, only the target of that Shoot action can be selected for this action (and vice versa). ⏎ Once during each of their activations, whenever an enemy operative that has any of your Markerlight tokens performs the Dash, Charge, Fall Back or Reposition action, remove one of those tokens. ⏎ While only some PATHFINDER operatives can perform the Markerlight action, all PATHFINDER operatives can benefit from its effects. Whenever a friendly PATHFINDER operative is shooting with a weapon from its datacard (excluding ASSAULT GRENADIER ’s fusion grenade), it has additional rules determined by the number of your Markerlight tokens the target has. These are cumulative, so if an enemy operative has two of your Markerlight tokens, the friendly operative shooting it has the rules for 1 and 2 tokens during that sequence. ⏎ MARKER­LIGHT TOKENS ADDITIONAL RULES 1 Saturate and Balanced weapon rules. 2 Improve the Hit stat of that friendly operative’s ranged weapons by 1 (to a maximum of 3+). 3 The target cannot be obscured. 4 Seek Light weapon rule. 5 Seek weapon rule if the target is within 8".
   - wahapedia.en＝Select one enemy operative visible to this operative. That enemy operative gains one of your Markerlight tokens (to a maximum of five). ⏎ An operative cannot perform this action while within control range of an enemy operative. If an operative (excluding MB3 RECON DRONE) would perform the Shoot action (excluding Guard) and this action during the same activation, only the target of that Shoot action can be selected for this action (and vice versa). ⏎ Once during each of their activations, whenever an enemy operative that has any of your Markerlight tokens performs the Dash, Charge, Fall Back or Reposition action, remove one of those tokens. ⏎ While only some PATHFINDER operatives can perform the Markerlight action, all PATHFINDER operatives can benefit from its effects. Whenever a friendly PATHFINDER operative is shooting with a weapon from its datacard (excluding ASSAULT GRENADIER’s fusion grenade), it has additional rules determined by the number of your Markerlight tokens the target has. These are cumulative, so if an enemy operative has two of your Markerlight tokens, the friendly operative shooting it has the rules for 1 and 2 tokens during that sequence. ⏎ MARKER­LIGHT TOKENS ⏎ ADDITIONAL RULES ⏎ 1 ⏎ Saturate and Balanced weapon rules. ⏎ 2 ⏎ Improve the Hit stat of that friendly operative’s ranged weapons by 1 (to a maximum of 3+). ⏎ 3 ⏎ The target cannot be obscured. ⏎ 4 ⏎ Seek Light weapon rule. ⏎ 5 ⏎ Seek weapon rule if the target is within 8".
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `operatives[1].abilities[1]|text`（Fearless on the Frontline）
   - site.en＝This operative can perform the Markerlight action while within control range of an enemy operative (taking precedence over the Markerlight action’s normal conditions). In addition, this operative can perform the Fall Back action for 1 less AP.
   - wahapedia.en＝This operative can perform the Markerlight action while within control range of an enemy operative (this takes precedence over the Markerlight action’s normal conditions). In addition, this operative can perform the Fall Back action for 1 less AP.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
5. [wording] `ploys.firefight[3]|text`（POINT-BLANK FUSILLADE）
   - site.en＝Use this firefight ploy when a friendly PATHFINDER operative (excluding DRONE) is retaliating, if it wasn’t within control range of enemy operatives at the start of that activation / counteraction. You can use one of its ranged weapons as a melee weapon (excluding a weapon that has the word ‘grenade’ in its name) during that sequence. If you do, you cannot block during that sequence, and the following weapon rules have no effect on its weapons until the end of that sequence: Devastating, Piercing, Torrent. If that friendly operative is ready, has an Engage order and is retaliating with a pulse weapon, you resolve the first attack dice (i.e. defender instead of attacker).
   - wahapedia.en＝Use this firefight ploy when a friendly PATHFINDER operative (excluding DRONE) is retaliating, if it wasn’t within control range of enemy operatives at the start of that activation/counteraction. You can use one of its ranged weapons as a melee weapon (excluding a weapon that has the word ‘grenade’ in its name) during that sequence. If you do, you cannot block during that sequence, and the following weapon rules have no effect on its weapons until the end of that sequence: Devastating, Piercing, Torrent. If that friendly operative is ready, has an Engage order and is retaliating with a pulse weapon, you resolve the first attack dice (i.e. defender instead of attacker).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### phobos-strike-team（数值 0／规则 0／文本 6／条目 0）

#### 文本不一致（6 处）

1. [wording] `faction_rules[0]|text`（Omni-Scrambler）
   - site.en＝Backpack-mounted omni-scramblers serve to disrupt enemy communications. ⏎ STRATEGIC GAMBIT if a friendly INFILTRATOR operative is in the killzone. Select one enemy operative visible to a friendly INFILTRATOR operative, or within 6" of a friendly VOXBREAKER operative. In the Firefight phase of this turning point, that enemy operative cannot be activated or perform actions until one of the following is true: ⏎ - Your opponent has completed the activation of a number of enemy operatives equal to the number of friendly INFILTRATOR operatives in the killzone when this STRATEGIC GAMBIT was used. ⏎ - It’s the last enemy operative to be activated.
   - wahapedia.en＝STRATEGIC GAMBIT if a friendly INFILTRATOR operative is in the killzone. Select one enemy operative visible to a friendly INFILTRATOR operative, or within 6" of a friendly VOXBREAKER operative. In the Firefight phase of this turning point, that enemy operative cannot be activated or perform actions until one of the following is true: ⏎ Your opponent has completed the activation of a number of enemy operatives equal to the number of friendly INFILTRATOR operatives in the killzone when this STRATEGIC GAMBIT was used. ⏎ It’s the last enemy operative to be activated.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（Terror）
   - site.en＝Dedicated terror troops, Space Marine Reivers utilise skull masks, shock grenades and vox-enhanced roars to terrify their victims. ⏎ Whenever an enemy operative is within 3" of friendly REIVER operatives, your opponent must spend 1 additional AP for that enemy operative to perform the Pick Up Marker and mission actions. ⏎ Whenever determining control of a marker, treat the total APL stat of enemy operatives that contest it as 1 lower if at least one of those enemy operatives is within 3" of friendly REIVER operatives. Note this isn’t a change to the APL stat, so any changes are cumulative with this.
   - wahapedia.en＝Whenever an enemy operative is within 3" of friendly REIVER operatives, your opponent must spend 1 additional AP for that enemy operative to perform the Pick Up Marker and mission actions. ⏎ Whenever determining control of a marker, treat the total APL stat of enemy operatives that contest it as 1 lower if at least one of those enemy operatives is within 3" of friendly REIVER operatives. Note this isn’t a change to the APL stat, so any changes are cumulative with this.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[2]|text`（Astartes）
   - site.en＝These genetically modified superhumans are made for one purpose: war. ⏎ During each friendly PHOBOS STRIKE TEAM operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions, a bolt weapon must be selected for at least one of them. A bolt weapon is any ranged weapon that includes ‘bolt’ in its name, e.g. marksman bolt carbine, special issue bolt pistol, etc. ⏎ Each friendly PHOBOS STRIKE TEAM operative can counteract regardless of its order.
   - wahapedia.en＝During each friendly PHOBOS STRIKE TEAM operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions, a bolt weapon must be selected for at least one of them. A bolt weapon is any ranged weapon that includes ‘bolt’ in its name, e.g. marksman bolt carbine, special issue bolt pistol, etc. ⏎ Each friendly PHOBOS STRIKE TEAM operative can counteract regardless of its order.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `faction_rules[3]|text`（Multi-Spectrum Array）
   - site.en＝Feeding into the auto-senses of the bearer’s armour, the multi-spectrum array’s powerful augurs help to reveal hidden foes. ⏎ Whenever a friendly INCURSOR operative is shooting, enemy operatives cannot be obscured.
   - wahapedia.en＝Whenever a friendly INCURSOR operative is shooting, enemy operatives cannot be obscured.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
5. [wording] `operatives[1].abilities[0]|text`（Strategic Oversight）
   - site.en＝In the Ready step of each Strategy phase, when you gain CP, if this operative is in the killzone and not within control range of enemy operatives, you can use this rule. If you do, roll one D6: on a 4+, you gain one additional CP.
   - wahapedia.en＝In the Ready step of each Strategy phase, when you gain CP, if this operative is in the killzone and isn’t within control range of enemy operatives, you can use this rule. If you do, roll one D6: on a 4+, you gain one additional CP.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
6. [wording] `ploys.strategy[0]|text`（GUERRILLA WARFARE）
   - site.en＝Friendly PHOBOS STRIKE TEAM operatives can perform the following unique action: GUERRILLA WARFARE 1AP Change this operative’s order. An operative cannot perform this action while within control range of an enemy operative.
   - wahapedia.en＝Friendly PHOBOS STRIKE TEAM operatives can perform the following unique action: GUERRILLA WARFARE1AP Change this operative’s order. An operative cannot perform this action while within control range of an enemy operative.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### plague-marines（数值 0／规则 0／文本 3／条目 0）

#### 文本不一致（3 处）

1. [wording] `faction_rules[0]|text`（Astartes）
   - site.en＝Space Marines are genetically augmented transhumans forged for only one purpose: war. ⏎ During each friendly PLAGUE MARINE operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions, a bolt pistol, boltgun or PSYCHIC weapon must be selected for at least one of them. You cannot select the same PSYCHIC ranged weapon more than once per activation. ⏎ Each friendly PLAGUE MARINE operative can counteract regardless of its order.
   - wahapedia.en＝During each friendly PLAGUE MARINE operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions, a bolt pistol, boltgun or PSYCHIC weapon must be selected for at least one of them. You cannot select the same PSYCHIC ranged weapon more than once per activation. ⏎ Each friendly PLAGUE MARINE operative can counteract regardless of its order.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（Poison）
   - site.en＝Nurgle deals in warp-tainted poisons, toxins, viral plagues and sicknesses of the soul that defy both natural resilience and medical intervention. ⏎ Some weapons in this team’s rules have the Poison weapon rule. ⏎ * Poison: In the Resolve Attack Dice step, if you inflict damage with any successes, the operative this weapon is being used against (excluding friendly PLAGUE MARINE operatives) gains one of your Poison tokens (if it doesn’t already have one). Whenever an operative that has one of your Poison tokens is activated, inflict 1 damage on it.
   - wahapedia.en＝Some weapons in this team’s rules have the Poison weapon rule. ⏎ *Poison: In the Resolve Attack Dice step, if you inflict damage with any successes, the operative this weapon is being used against (excluding friendly PLAGUE MARINE operatives) gains one of your Poison tokens (if it doesn’t already have one). Whenever an operative that has one of your Poison tokens is activated, inflict 1 damage on it.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[2]|text`（Disgustingly Resilient）
   - site.en＝The followers of Nurgle possess extreme resilience to bullet and blade, for their hideous forms are swollen by death, decay and disease. ⏎ Whenever an attack dice inflicts damage of 3 or more on a friendly PLAGUE MARINE operative, roll one D6: on a 4+, subtract 1 from that inflicted damage.
   - wahapedia.en＝Whenever an attack dice inflicts damage of 3 or more on a friendly PLAGUE MARINE operative, roll one D6: on a 4+, subtract 1 from that inflicted damage.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### ratlings（数值 0／规则 0／文本 4／条目 0）

#### 文本不一致（4 处）

1. [wording] `faction_rules[0]|text`（Scarper）
   - site.en＝Despite their small stature, Ratlings are fleet of foot, using their speed and agility to outpace and evade their foes. ⏎ After each enemy operative’s activation, before the next operative is activated, you can perform a free Dash action with one friendly RATLING operative (excluding BULLGRYN, OGRYN and SNEAK), but it cannot end that move within 3" of an enemy operative unless it’s not visible to every enemy operative when it ends that move. ⏎ Each friendly operative can only do this once per turning point, and cannot do so after the final activation of the turning point.
   - wahapedia.en＝After each enemy operative’s activation, before the next operative is activated, one friendly RATLING operative (excluding BULLGRYN, OGRYN and SNEAK) can perform a free Dash action, but it cannot end that move within 3" of an enemy operative unless it’s not visible to every enemy operative when it ends that move. ⏎ Each friendly operative can only do this once per turning point, and cannot do so after the final activation of the turning point.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `operatives[7].abilities[0]|text`（SLINGSHOT）
   - site.en＝Select a point on a terrain feature; that point must be visible to and within 6" of this operative. Remove this operative from the killzone and set it back up in a location it can be placed wholly within 6" horizontally of that point, not within control range of enemy operatives, and with that point visible to it. This action is treated as a Reposition action. This operative cannot perform this action while within control range of an enemy operative, or during an activation in which it performed the Charge, Fall Back or Shoot action (or vice versa).
   - wahapedia.en＝Select a point on a terrain feature; that point must be visible to and within 6" of this operative. Remove this operative from the killzone and set it back up wholly within 6" horizontally of that point, not within control range of enemy operatives, and with that point visible to it. This action is treated as a Reposition action. This operative cannot perform this action while within control range of an enemy operative, or during an activation in which it performed the Charge, Fall Back or Shoot action (or vice versa).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `ploys.firefight[1]|text`（LARCENOUS）
   - site.en＝Use this firefight ploy during a friendly RATLING operative’s activation (excluding OGRYN or BULLGRYN). Until the end of that activation, that operative doesn’t have to control a marker to perform the Pick Up Marker or mission actions that usually require this (taking precedence over that action’s conditions – it only needs to contest the marker), and having an enemy operative within its control range doesn’t prevent it from doing so.
   - wahapedia.en＝Use this firefight ploy during a friendly RATLING operative’s activation (excluding OGRYN or BULLGRYN). Until the end of that activation, that operative doesn’t have to control a marker to perform the Pick Up Marker or mission actions that usually require this (this takes precedence over that action’s conditions – it only needs to contest the marker), and having an enemy operative within its control range doesn’t prevent it from doing so.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `ploys.firefight[3]|text`（SHOOT AND HIDE）
   - site.en＝Use this firefight ploy after a friendly RATLING operative that has an Engage order performs the Shoot action with a rifle. If it’s more than 3" from enemy operatives, or not visible to every enemy operative, you can change its order to Conceal. Alternatively, use this firefight ploy while a friendly RATLING operative on Vantage terrain is shooting. When determining visibility for that action, ignore ramparts less than 2" tall within that operative’s control range.
   - wahapedia.en＝Use this firefight ploy after a friendly RATLING operative that has an Engage order performs the Shoot action with a rifle. If it’s more than 3" from enemy operatives, or not visible to every enemy operative, you can change its order to Conceal. Alternatively, use this firefight ploy when a friendly RATLING operative is on Vantage terrain and is shooting. During that action, you can ignore ramparts less than 2" tall within its control range when determining visibility.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### raveners（数值 0／规则 0／文本 7／条目 0）

#### 文本不一致（7 处）

1. [wording] `faction_rules[0]|text`（Burrow）
   - site.en＝Raveners will emerge from their tunnels to strike at unsuspecting victims, then disappear again before their foe can properly react. ⏎ When setting up a RAVENER kill team before the battle, your first two operatives must be set up as normal. Each other friendly RAVENER operative thereafter can be set up underground: place it to one side instead of in the killzone. ⏎ In the Firefight phase, friendly RAVENER operatives set up underground are activated and can counteract as normal. Whenever a friendly RAVENER operative is underground, it cannot perform any actions other than Burrow. At the end of the battle, each friendly RAVENER operative that’s underground is incapacitated. ⏎ Friendly RAVENER operatives can perform the following unique action:
   - wahapedia.en＝When setting up a RAVENER kill team before the battle, your first two operatives must be set up as normal. Each other friendly RAVENER operative thereafter can be set up underground: place it to one side instead of in the killzone. ⏎ In the Firefight phase, friendly RAVENER operatives set up underground are activated and can counteract as normal. Whenever a friendly RAVENER operative is underground, it cannot perform any actions other than Burrow. At the end of the battle, each friendly RAVENER operative that’s underground is incapacitated. ⏎ Friendly RAVENER operatives can perform the following unique action:
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（BURROW 1AP）
   - site.en＝If this operative is underground, set it up on your TUNNEL in a location it can be placed (it’s no longer underground, and it can be set up within control range of enemy operatives). Until the end of the activation / counteraction, subtract 2" from its Move stat. ⏎ Alternatively, instead of resolving the above effect, if this operative is in the killzone and on your TUNNEL, remove it from the killzone: it’s now underground. ⏎ An operative cannot perform this action while carrying a marker, or if it isn’t either underground or on your TUNNEL.
   - wahapedia.en＝If this operative is underground, set it up on your TUNNEL in a location it can be placed (it’s no longer underground, and it can be set up within control range of enemy operatives). Until the end of the activation/counteraction, subtract 2" from its Move stat. ⏎ Alternatively, instead of resolving the above effect, if this operative is in the killzone and on your TUNNEL, remove it from the killzone: it’s now underground. ⏎ An operative cannot perform this action while carrying a marker, or if it isn’t either underground or on your TUNNEL.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[2]|text`（Tunnel）
   - site.en＝Raveners dig extensive tunnel networks in the ground and foundations beneath their prey’s feet, enabling the Hive Mind’s elite creations to outmanoeuvre and ambush their prey. ⏎ At the end of the Set Up Operatives step, place your Tunnel marker numbered ‘0’ on the killzone floor, wholly within your drop zone and touching your killzone edge. As a STRATEGIC GAMBIT in the first four turning points, you can place your next numbered Tunnel marker on the killzone floor wholly within 5" of your preceding Tunnel marker. This means that, as the battle progresses, you can have a series of sequentially numbered Tunnel markers (0, 1, 2, 3 and 4). Once you have placed five Tunnel markers, don’t place any more (i.e. if your battle lasts more than four turning points). ⏎ Your Tunnel markers and the area between your sequentially numbered markers (i.e. between 0 and 1, 1 and 2, etc.), create your TUNNEL. ⏎ In a killzone that uses the close quarters rules (e.g. Killzone: Tomb World), your ⏎ TUNNEL ⏎ and the distance between your Tunnel markers can be measured through Wall terrain.In a killzone that uses the hazardous areas rules (e.g. Killzone: Bheta Decima), for the purposes of the Restricted Movement rule, parts of a Tunnel marker that are touching a hazardous area are treated as a hazardous area. ⏎ In this example, operative A is on your TUNNEL as it’s on the area between markers 0 and 1. Operative B is also on your TUNNEL as it’s touching one of your Tunnel markers. Operative C is not on your TUNNEL as markers 1 and 3 are not sequential, so the area between those markers is not part of your TUNNEL.
   - wahapedia.en＝At the end of the Set Up Operatives step, place your Tunnel marker numbered ‘0’ on the killzone floor, wholly within your drop zone and touching your killzone edge. As a STRATEGIC GAMBIT in the first four turning points, you can place your next numbered Tunnel marker on the killzone floor wholly within 5" of your preceding Tunnel marker. This means that, as the battle progresses, you can have a series of sequentially numbered Tunnel markers (0, 1, 2, 3 and 4). Once you have placed five Tunnel markers, don’t place any more (i.e. if your battle lasts more than four turning points). ⏎ Your Tunnel markers and the area between your sequentially numbered markers (i.e. between 0 and 1, 1 and 2, etc.), create your TUNNEL. ⏎ In a killzone that uses the close quarters rules (e.g. Killzone: Tomb World), your TUNNEL ⏎ and the distance between your Tunnel markers can be measured through Wall terrain.In a killzone that uses the hazardous areas rules (e.g. Killzone: Bheta Decima), for the purposes of the Restricted Movement rule, parts of a Tunnel marker that are touching a hazardous area are treated as a hazardous area. ⏎ In this example, operative A is on your TUNNEL as it’s on the area between markers 0 and 1. Operative B is also on your TUNNEL as it’s touching one of your Tunnel markers. Operative C is not on your TUNNEL as markers 1 and 3 are not sequential, so the area between those markers is not part of your TUNNEL.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `faction_rules[3]|text`（Predatory Instincts）
   - site.en＝Seemingly driven by an all-consuming hunger, and with hyper-adapted reflexes, Raveners are deadly blurs of muscle, talons and fangs. ⏎ During each friendly RAVENER operative’s activation, it can perform two Fight actions. ⏎ Each friendly RAVENER operative can counteract regardless of its order. Whenever it does: ⏎ - You can change its order first, or change its order instead of performing an action (for the latter, still treat it as having counteracted this turning point). ⏎ - During that counteraction, if it doesn’t perform a mission action it can perform a free Burrow action.
   - wahapedia.en＝During each friendly RAVENER operative’s activation, it can perform two Fight actions. ⏎ Each friendly RAVENER operative can counteract regardless of its order. Whenever it does: ⏎ You can change its order first, or change its order instead of performing an action (for the latter, still treat it as having counteracted this turning point). ⏎ During that counteraction, if it doesn’t perform a mission action it can perform a free Burrow action.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
5. [wording] `operatives[2].abilities[0]|text`（Subterranean Ambush）
   - site.en＝Once per turning point in the Firefight phase, after an enemy operative performs an action in which it moves more than 2" and ends within 2" of your TUNNEL, if this operative is underground and is either ready or hasn’t counteracted during this turning point, you can interrupt to use this rule. If you do, activate or counteract with this operative (as appropriate), but during its activation /counteraction it must shoot against or fight against that enemy operative, and cannot do so against any other enemy operatives until it does (if this isn’t possible, this operative’s activation/counteraction is cancelled and this rule hasn’t been used). After completing this operative’s activation/counteraction, continue that enemy operative’s activation/counteraction (if possible and relevant).
   - wahapedia.en＝Once per turning point in the Firefight phase, after an enemy operative performs an action in which it moves more than 2" and ends within 2" of your TUNNEL, if this operative is underground and is either ready or hasn’t counteracted during this turning point, you can interrupt to use this rule. If you do, activate or counteract with this operative (as appropriate), but during its activation/counteraction it must shoot against or fight against that enemy operative, and cannot do so against any other enemy operatives until it does (if this isn’t possible, this operative’s activation/counteraction is cancelled and this rule hasn’t been used). After completing this operative’s activation/counteraction, continue that enemy operative’s activation/counteraction (if possible and relevant).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
6. [wording] `operatives[2].abilities[1]|text`（Hypersensory Hunter）
   - site.en＝This operative can perform the Charge action while it has a Conceal order if it performed the Burrow action during the same activation / counteraction.
   - wahapedia.en＝This operative can perform the Charge action while it has a Conceal order if it performed the Burrow action during the same activation/counteraction.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
7. [wording] `ploys.strategy[0]|text`（DEATH FROM BELOW）
   - site.en＝Whenever a friendly RAVENER operative is fighting: If it’s performed the Burrow action during that activation / counteraction, its melee weapons have the Balanced weapon rule. If it’s on your TUNNEL, its melee weapons have the Ceaseless weapon rule.
   - wahapedia.en＝Whenever a friendly RAVENER operative is fighting: If it’s performed the Burrow action during that activation/counteraction, its melee weapons have the Balanced weapon rule. If it’s on your TUNNEL, its melee weapons have the Ceaseless weapon rule.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### sanctifiers（数值 0／规则 2／文本 3／条目 4）

#### 规则不一致（2 处）

1. [weapon_rules] `operatives[2].weapons[1]|rules`（Twin hand flamers (twin torrent)）
   - site＝["Saturate", "Torrent 0\"", "Twin Torrent 1", "Blaze *"]
   - wahapedia＝["Saturate", "Torrent 0\"", "Twin Torrent*", "Blaze*"]
   - 裁定：取 wahapedia（主会话裁定）；依据：site “Twin Torrent 1” 是把脚注星号误读成了 “ 1”（对照同列表内真实数值规则 “Limited 1” 的写法，Twin Torrent 无数值档），规则体系不存在 “Twin Torrent 1”；wahapedia “Twin Torrent*” 保留星号。与官方原文已核实的同类错误（Torrent 0”*）同构。
2. [weapon_rules] `operatives[6].weapons[1]|rules`（Wreathe in fire）
   - site＝["Blast 1\"", "Limited 1", "Wreathed 1", "Blaze *"]
   - wahapedia＝["Blast 1\"", "Limited 1", "Wreathed*", "Blaze*"]
   - 裁定：取 wahapedia（主会话裁定）；依据：site “Wreathed 1” 是把脚注星号误读成了 “ 1”，规则体系不存在 “Wreathed 1” 数值档；wahapedia “Wreathed*” 保留星号。与官方原文已核实的同类错误（Torrent 0”*）同构。

#### 文本不一致（3 处）

1. [wording] `equipment.faction[0]|text`（SANCTIFICATION ORBS）
   - site.en＝Once per turning point, one friendly SANCTIFIER operative (excluding CHERUB, DEATH CULT ASSASSIN and MIRACULIST) can perform the following unique action: SANCTIFICATION ORB 1AP Select one enemy operative visible to and within 6" of this operative. That operative and each other enemy operative within 1" of it takes a doused test. For an operative to take a doused test, roll one D6: on a 3+, it gains one of your Doused tokens. Whenever a friendly SANCTIFIER operative is shooting an operative that has one of your Doused tokens with a weapon that has the Blaze weapon rule, that weapon also has the Seek weapon rule. After a friendly SANCTIFIER operative uses a weapon that has the Blaze weapon rule against an enemy operative that has one of your Doused tokens, remove that token (even if the Seek weapon rule wasn’t used). This operative cannot perform this action while within control range of an enemy operative.
   - wahapedia.en＝Once per turning point, one friendly SANCTIFIER operative (excluding CHERUB, DEATH CULT ASSASSIN and MIRACULIST) can perform the following unique action: SANCTIFICATION ORB1AP Select one enemy operative visible to and within 6" of this operative. That operative and each other enemy operative within 1" of it takes a doused test. For an operative to take a doused test, roll one D6: on a 3+, it gains one of your Doused tokens. Whenever a friendly SANCTIFIER operative is shooting an operative that has one of your Doused tokens with a weapon that has the Blaze weapon rule, that weapon also has the Seek weapon rule. After a friendly SANCTIFIER operative uses a weapon that has the Blaze weapon rule against an enemy operative that has one of your Doused tokens, remove that token (even if the Seek weapon rule wasn’t used). This operative cannot perform this action while within control range of an enemy operative.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[0]|text`（Blaze）
   - site.en＝Only in holy fire can deviance be absolved. With flamer and burning hands the faithful purge the malignant taint of heresy. ⏎ Some weapons in this team’s rules have the Blaze weapon rule below. ⏎ * Blaze: If you inflict damage with any critical successes, the operative this weapon is being used against gains one of your Blaze tokens (if it doesn’t already have one). Whenever an operative that has one of your Blaze tokens is activated, inflict D3 damage on it. Then that operative’s controlling player selects one of the following: ⏎ - Roll one D6: on a 3+, remove that token. ⏎ - Subtract 1 from the operative’s APL stat until the end of that activation to remove that token.
   - wahapedia.en＝Some weapons in this team’s rules have the Blaze weapon rule below. ⏎ *Blaze: If you inflict damage with any critical successes, the operative this weapon is being used against gains one of your Blaze tokens (if it doesn’t already have one). Whenever an operative that has one of your Blaze tokens is activated, inflict D3 damage on it. Then that operative’s controlling player selects one of the following: ⏎ Roll one D6: on a 3+, remove that token. ⏎ Subtract 1 from the operative’s APL stat until the end of that activation to remove that token.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[1]|text`（Ministorum Sermon）
   - site.en＝A mighty orator booms out an impassioned sermon. The fire and brimstone words inflame the zeal of their followers, enabling them to shrug off wounds and remain in the fight. ⏎ STRATEGIC GAMBIT. Select one friendly SANCTIFIER operative. If a friendly CONFESSOR operative hasn’t been incapacitated, you must select it. Until you use this STRATEGIC GAMBIT again during the battle, that operative has the ORATOR keyword. ⏎ Whenever a friendly SANCTIFIER operative is within 3" of a friendly ORATOR operative (or 6" if the ORATOR is a CONFESSOR), that friendly SANCTIFIER operative is benefitting from the SERMON. ⏎ Whenever a friendly SANCTIFIER operative is activated within 3" of a friendly ORATOR operative (or 6" if the ORATOR is a CONFESSOR), that friendly SANCTIFIER operative is benefitting from the SERMON until the end of that activation (i.e. even if it then moves more than the distance requirement from the ORATOR operative). ⏎ Whenever a friendly SANCTIFIER operative is benefitting from the SERMON, Normal and Critical Dmg of 4 or more inflicts 1 less damage on it.
   - wahapedia.en＝STRATEGIC GAMBIT. Select one friendly SANCTIFIER operative. If a friendly CONFESSOR operative hasn’t been incapacitated, you must select it. Until you use this STRATEGIC GAMBIT again during the battle, that operative has the ORATOR keyword. ⏎ Whenever a friendly SANCTIFIER operative is within 3" of a friendly ORATOR operative (or 6" if the ORATOR is a CONFESSOR), that friendly SANCTIFIER operative is benefitting from the SERMON. ⏎ Whenever a friendly SANCTIFIER operative is activated within 3" of a friendly ORATOR operative (or 6" if the ORATOR is a CONFESSOR), that friendly SANCTIFIER operative is benefitting from the SERMON until the end of that activation (i.e. even if it then moves more than the distance requirement from the ORATOR operative). ⏎ Whenever a friendly SANCTIFIER operative is benefitting from the SERMON, Normal and Critical Dmg of 4 or more inflicts 1 less damage on it.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。

#### 条目差异（4 处）

1. [missing_site] `operatives[1].abilities[waha:0]`（Cherub）
   - 仅 wahapedia 有：Cherub
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
2. [missing_site] `operatives[3].abilities[waha:0]`（TRAINED ASSASSIN）
   - 仅 wahapedia 有：TRAINED ASSASSIN
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
3. [missing_site] `operatives[10].abilities[waha:0]`（MEDIKIT）
   - 仅 wahapedia 有：MEDIKIT
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
4. [missing_waha] `operatives[1].abilities[0]`（INCENTIVISE）
   - 仅 site 有：INCENTIVISE
   - 判定：wahapedia 缺该条目；合并以 site 为准。


### scout-squad（数值 0／规则 0／文本 1／条目 0）

#### 文本不一致（1 处）

1. [wording] `faction_rules[0]|text`（Forward Scouting）
   - site.en＝Central to the role of Space Marine Scouts is ranging ahead of the strike force they are attached to, spending extensive periods laying traps for the foe, harassing enemy patrols, gathering intelligence and reconnoitring the ground in preparation for the Chapter’s assault force. ⏎ At the end of the Set Up Operatives step, you can select and resolve up to six Forward Scouting options. Each option has a number in brackets, which is the maximum number of times you can select and resolve it for the battle. For example, your six selections could be Reposition (2), Trip Alarm (2), Booby Trap (1) and Diversion (1). If both players have this rule, alternate resolving selection by selection, starting with the player with initiative.
   - wahapedia.en＝At the end of the Set Up Operatives step, you can select and resolve up to six Forward Scouting options. Each option has a number in brackets, which is the maximum number of times you can select and resolve it for the battle. For example, your six selections could be Reposition (2), Trip Alarm (2), Booby Trap (1) and Diversion (1). If both players have this rule, alternate resolving selection by selection, starting with the player with initiative.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### spectre-squad（数值 0／规则 0／文本 5／条目 0）

#### 文本不一致（5 处）

1. [wording] `equipment.faction[3]|text`（ADVANCED CAMOUFLAGE）
   - site.en＝Friendly SPECTRE SQUAD operatives (excluding VOX-RELAY BEACON) can perform the following unique action: ADVANCED CAMOUFLAGE 1AP Until the start of this operative’s next activation, while it has a Conceal order and is in cover, it cannot be selected as a valid target, taking precedence over all other rules (e.g. Seek, Vantage terrain) except being within 2". This operative cannot perform this action while visible to and within 3" of an enemy operative.
   - wahapedia.en＝Friendly SPECTRE SQUAD operatives (excluding VOX-RELAY BEACON) can perform the following unique action: ADVANCED CAMOUFLAGE1AP Until the start of this operative’s next activation, while it has a Conceal order and is in cover, it cannot be selected as a valid target, taking precedence over all other rules (e.g. Seek, Vantage terrain) except being within 2". This operative cannot perform this action while visible to and within 3" of an enemy operative.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[0]|text`（Elite Fieldcraft）
   - site.en＝Veteran combatants and expert scouts, Spectre Squad operatives are highly skilled in reactive warfare, reading their enemies’ movements and using the terrain to outmanoeuvre and ambush them. ⏎ In the Ready step of each Strategy phase, you gain 1 Fieldcraft point, or 2 if a friendly SPECTRE SQUAD VOX-OPERATOR operative is in the killzone and isn’t within control range of enemy operatives. At the end of each turning point, discard your Fieldcraft points. After an enemy operative that has an Engage order performs an action during its activation, you can spend 1 of your Fieldcraft points to interrupt that activation. If you do, a ready friendly SPECTRE SQUAD operative that isn’t within control range of any other enemy operatives can perform a free Shoot (excluding Guard), Dash or Reposition action. ⏎ You cannot interrupt each enemy operative’s activation more than once per activation (including Guard), and each friendly operative cannot perform more than one free action per turning point as a result of this rule. ⏎ If it’s the Shoot action, you can change that friendly operative’s order to perform this action. You cannot select any other enemy operative as a valid target during that action. Being within that enemy operative’s control range (but no others) doesn’t prevent that friendly operative from performing that action, in which case follow the rules for a point-blank shot from the Guard action. ⏎ If it’s the Reposition action, that friendly operative cannot perform that action again during the turning point. If it’s the Dash or Reposition action, that friendly operative cannot end this move closer to that enemy operative or your opponent’s drop zone (unless it ends that move wholly within your drop zone). In a killzone that uses the close quarters rules (e.g. Killzone: Tomb World), ignore Wall terrain when determining closer and you cannot teleport.
   - wahapedia.en＝In the Ready step of each Strategy phase, you gain 1 Fieldcraft point, or 2 if a friendly SPECTRE SQUAD VOX-OPERATOR operative is in the killzone and isn’t within control range of enemy operatives. At the end of each turning point, discard your Fieldcraft points. After an enemy operative that has an Engage order performs an action during its activation, you can spend 1 of your Fieldcraft points to interrupt that activation. If you do, a ready friendly SPECTRE SQUAD operative that isn’t within control range of any other enemy operatives can perform a free Shoot (excluding Guard), Dash or Reposition action. ⏎ You cannot interrupt each enemy operative’s activation more than once per activation (including Guard), and each friendly operative cannot perform more than one free action per turning point as a result of this rule. ⏎ If it’s the Shoot action, you can change that friendly operative’s order to perform this action. You cannot select any other enemy operative as a valid target during that action. Being within that enemy operative’s control range (but no others) doesn’t prevent that friendly operative from performing that action, in which case follow the rules for a point-blank shot from the Guard action. ⏎ If it’s the Reposition action, that friendly operative cannot perform that action again during the turning point. If it’s the Dash or Reposition action, that friendly operative cannot end this move closer to that enemy operative or your opponent’s drop zone (unless it ends that move wholly within your drop zone). In a killzone that uses the close quarters rules (e.g. Killzone: Tomb World), ignore Wall terrain when determining closer and you cannot teleport.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[1]|text`（Camo Cloaks）
   - site.en＝Though not as advanced as camelioline, the camouflage cloaks issued to Spectre Squads help to conceal them in dense terrain, especially when coupled with the operatives’ veteran skills in evading detection. ⏎ Whenever an operative is shooting a friendly SPECTRE SQUAD operative (excluding VOX-RELAY BEACON), if you can retain any cover saves, you can retain one additional cover save, or you can retain one cover save as a critical success instead. This isn’t cumulative with improved cover saves from Vantage terrain.
   - wahapedia.en＝Whenever an operative is shooting a friendly SPECTRE SQUAD operative (excluding VOX-RELAY BEACON), if you can retain any cover saves, you can retain one additional cover save, or you can retain one cover save as a critical success instead. This isn’t cumulative with improved cover saves from Vantage terrain.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `operatives[1].abilities[1]|text`（Expendable）
   - site.en＝This operative cannot perform any actions other than Signal. It cannot counteract, retaliate or assist in a fight. This operative cannot contest markers or areas of the killzone, and is ignored for your opponent’s kill / elimination op (when it’s incapacitated, and when determining your starting number of operatives). It’s also ignored for victory conditions and scoring VPs if either require operatives to ‘escape’, ‘survive’ or be incapacitated by enemy operatives (if it escapes/survives/is incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.). Operatives can move through this operative. Your opponent can ignore this operative’s control range at any time. Whenever a friendly SPECTRE SQUAD operative is performing the Shoot action and you’re selecting a valid target, you can ignore this operative’s control range. Note that control range wouldn’t be mutual when ignored.
   - wahapedia.en＝This operative cannot perform any actions other than Signal. It cannot counteract, retaliate or assist in a fight. This operative cannot contest markers or areas of the killzone, and is ignored for your opponent’s kill/elimination op (when it’s incapacitated, and when determining your starting number of operatives). It’s also ignored for victory conditions and scoring VPs if either require operatives to ‘escape’, ‘survive’ or be incapacitated by enemy operatives (if it escapes/survives/is incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.). Operatives can move through this operative. Your opponent can ignore this operative’s control range at any time. Whenever a friendly SPECTRE SQUAD operative is performing the Shoot action and you’re selecting a valid target, you can ignore this operative’s control range. Note that control range wouldn’t be mutual when ignored.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
5. [wording] `operatives[4].abilities[1]|text`（Scout Terrain）
   - site.en＝Terrain feature s within your territory or within 3" of this operative are scouted for friendly SPECTRE SQUAD operatives. Once in each of their activations, friendly SPECTRE SQUAD operatives can do one of the following: Ignore the first vertical distance of 2" it moves during one climb up if the terrain feature is scouted for friendly SPECTRE SQUAD operatives. Perform the Operate Hatch action for 1 less AP if the access point is scouted for friendly SPECTRE SQUAD operatives.
   - wahapedia.en＝Terrain features within your territory or within 3" of this operative are scouted for friendly SPECTRE SQUAD operatives. Once in each of their activations, friendly SPECTRE SQUAD operatives can do one of the following: Ignore the first vertical distance of 2" it moves during one climb up if the terrain feature is scouted for friendly SPECTRE SQUAD operatives. Perform the Operate Hatch action for 1 less AP if the access point is scouted for friendly SPECTRE SQUAD operatives.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### tempestus-aquilons（数值 0／规则 0／文本 5／条目 8）

- 说明：特工 ordinal 两源错位（1 对按英文名重配）

#### 文本不一致（5 处）

1. [wording] `faction_rules[0]|text`（Drop Insertion）
   - site.en＝Whether descending on thrumming grav-chutes from the holds of gunships, dropping through blasted rents within cramped vessels or leaping from the ruins of towering hab-blocks, these warriors hit their enemies like thunderbolts from on high. ⏎ When setting up a TEMPESTUS AQUILON kill team before the battle, the first third of your kill team must be set up as normal. Each third thereafter can be set up above: place them to one side instead of in the killzone. For each third that’s set up above, you must set up the whole third in this way (not some of them), then place one of your Drop markers wholly within your drop zone. ⏎ As a STRATEGIC GAMBIT in the first and second turning point, you can move your Drop markers up to 4" horizontally. In a killzone that uses the close quarters rules (e.g. Killzone: Tomb World), this can be measured and moved through Wall terrain. ⏎ In the Firefight phase, friendly TEMPESTUS AQUILON operatives set up above are activated as normal. When you do, you can either expend or land that operative. If it lands, set it up in the killzone in a location it can be placed as follows (it’s no longer set up above): ⏎ - Within 3" horizontally of one of your Drop markers, or wholly within your drop zone. ⏎ - Not within control range of enemy operatives (unless you’re setting up a PRECURSOR operative, which can be set up within control range of an enemy operative). ⏎ - With no part of its base underneath Vantage terrain. ⏎ - With an order of your choice. ⏎ The operative is treated as performing the Reposition action (spend the AP accordingly), then continue its activation as normal. It’s obscured until the end of the next activation or the end of the turning point (whichever comes first). ⏎ Less than half of your operatives can be set up above by the end of the first turning point. In other words, by the end of the first turning point, more than half of your operatives must have been set up in the killzone during the battle. ⏎ When readying your operatives during the second and third turning points, remove one of your Drop markers. This means operatives still set up above are incapacitated at the end of the second turning point.
   - wahapedia.en＝When setting up a TEMPESTUS AQUILON kill team before the battle, the first third of your kill team must be set up as normal. Each third thereafter can be set up above: place them to one side instead of in the killzone. For each third that’s set up above, you must set up the whole third in this way (not some of them), then place one of your Drop markers wholly within your drop zone. ⏎ As a STRATEGIC GAMBIT in the first and second turning point, you can move your Drop markers up to 4" horizontally. In a killzone that uses the close quarters rules (e.g. Killzone: Tomb World), this can be measured and moved through Wall terrain. ⏎ In the Firefight phase, friendly TEMPESTUS AQUILON operatives set up above are activated as normal. When you do, you can either expend or land that operative. If it lands, set it up in the killzone in a location it can be placed as follows (it’s no longer set up above): ⏎ Within 3" horizontally of one of your Drop markers, or wholly within your drop zone. ⏎ Not within control range of enemy operatives (unless you’re setting up a PRECURSOR operative, which can be set up within control range of an enemy operative). ⏎ With no part of its base underneath Vantage terrain. ⏎ With an order of your choice. ⏎ The operative is treated as performing the Reposition action (spend the AP accordingly), then continue its activation as normal. It’s obscured until the end of the next activation or the end of the turning point (whichever comes first). ⏎ Less than half of your operatives can be set up above by the end of the first turning point. In other words, by the end of the first turning point, more than half of your operatives must have been set up in the killzone during the battle. ⏎ When readying your operatives during the second and third turning points, remove one of your Drop markers. This means operatives still set up above are incapacitated at the end of the second turning point.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（Grav‑Chute）
   - site.en＝Grav-chutes employ gravitic repulsion fields to allow their wearers to drop at a swift but measured pace and land safely, no matter from what height they fall. ⏎ Whenever a friendly TEMPESTUS AQUILON operative is dropping, ignore the vertical distance.
   - wahapedia.en＝Whenever a friendly TEMPESTUS AQUILON operative is dropping, ignore the vertical distance.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `operatives[2].abilities[1]|text`（Gunfight）
   - site.en＝Whenever an enemy operative within 8" of this operative shoots this operative, keep track of each attack dice that’s discarded as a fail. After the action, before incapacitated operatives are removed (including this one, if relevant), this operative can perform a free Shoot action (you can change its order to Engage to do so), but it can only target that enemy operative with its hot -shot laspistols (focused), and you only roll a number of attack dice equal to the opponent’s discarded attack dice plus one (to a maximum of four).
   - wahapedia.en＝Whenever an enemy operative within 8" of this operative shoots this operative, keep track of each attack dice that’s discarded as a fail. After the action, before incapacitated operatives are removed (including this one, if relevant), this operative can perform a free Shoot action (you can change its order to Engage to do so), but it can only target that enemy operative with its hot-shot laspistols (focused), and you only roll a number of attack dice equal to the opponent’s discarded attack dice plus one (to a maximum of four).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `ploys.firefight[0]|text`（HOT DROP）
   - site.en＝Use this firefight ploy after rolling your attack dice for a friendly TEMPESTUS AQUILON operative that’s wholly within your opponent’s territory, or either landed or drop ped from Vantage terrain at least 2" higher than the killzone floor during this activation. If the target is within 6" of it, you can re-roll any of your attack dice.
   - wahapedia.en＝Use this firefight ploy after rolling your attack dice for a friendly TEMPESTUS AQUILON operative that’s wholly within your opponent’s territory, or either landed or dropped from Vantage terrain at least 2" higher than the killzone floor during this activation. If the target is within 6" of it, you can re-roll any of your attack dice.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
5. [wording] `ploys.strategy[3]|text`（DROP AND SECURE）
   - site.en＝Select one marker. Until the Ready step of the next Strategy phase, when determining control of that marker, treat the total APL stat of friendly TEMPESTUS AQUILON operatives that contest it as 1 higher if at least one friendly TEMPESTUS AQUILON operative contests that marker. Note this isn’t a change to the APL stat, so any changes are cumulative with this. Whenever a friendly TEMPESTUS AQUILON operative is within 3" of that marker, add 1 to the Atk stat of its melee weapons (to a maximum of 4).
   - wahapedia.en＝Select one marker. Until the Ready step of the next turning point, when determining control of that marker, treat the total APL stat of friendly TEMPESTUS AQUILON operatives that contest it as 1 higher if at least one friendly TEMPESTUS AQUILON operative contests that marker. Note this isn’t a change to the APL stat, so any changes are cumulative with this. Whenever a friendly TEMPESTUS AQUILON operative is within 3" of that marker, add 1 to the Atk stat of its melee weapons (to a maximum of 4).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。

#### 条目差异（8 处）

1. [missing_site] `operatives[5].abilities[waha:2]`（Machine）
   - 仅 wahapedia 有：Machine
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
2. [missing_site] `operatives[5].abilities[waha:3]`（Turret）
   - 仅 wahapedia 有：Turret
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
3. [missing_site] `operatives[5].weapons[waha:2]`（Flamer）
   - 仅 wahapedia 有：Flamer
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
4. [missing_site] `operatives[5].weapons[waha:3]`（Grenade launcher (frag)）
   - 仅 wahapedia 有：Grenade launcher (frag)
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
5. [missing_site] `operatives[5].weapons[waha:4]`（Grenade launcher (krak)）
   - 仅 wahapedia 有：Grenade launcher (krak)
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
6. [missing_site] `operatives[5].weapons[waha:5]`（Hot‑shot volley gun (focused)）
   - 仅 wahapedia 有：Hot‑shot volley gun (focused)
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
7. [missing_site] `operatives[5].weapons[waha:6]`（Hot‑shot volley gun (sweeping)）
   - 仅 wahapedia 有：Hot‑shot volley gun (sweeping)
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
8. [missing_waha] `operatives[6]`（Aquilon Servo‑Sentry）
   - 仅 site 有：Aquilon Servo‑Sentry
   - 判定：wahapedia 缺该条目；合并以 site 为准。
   - 备注：site ordinal=6；wahapedia 将其内容并到前一特工卡（site operatives[5]）名下：多出武器 Flamer、Grenade launcher (frag)、Grenade launcher (krak)、Hot‑shot volley gun (focused)、Hot‑shot volley gun (sweeping)、多出能力 Machine、Turret


### vespid-stingwings（数值 0／规则 0／文本 3／条目 2）

#### 文本不一致（3 处）

1. [wording] `faction_rules[0]|text`（Communion）
   - site.en＝Other species struggle to understand and interact with Vespids. The T’au have managed to establish strong links through various technological aids, most notably their communion helms. The Vespids have accepted these aids as beneficial, but the true extent of their impact is unknown. ⏎ Communion points are used to maintain the tactical focus of friendly VESPID STINGWING operatives. In the Ready step of each Strategy phase, you gain D3 Communion points, plus 1 if a friendly OVERSIGHT DRONE operative is in the killzone. Communion points are used as follows (OVERSIGHT DRONE operatives aren’t affected by the following): ⏎ - Whenever a friendly VESPID STINGWING operative is performing the Shoot action, it can only target the closest enemy operative within 8" of it (excluding enemy operatives within control range of other friendly VESPID STINGWING operatives) unless you spend 1 of your Communion points. For weapons with the Blast and Torrent weapon rules, only the first target must be selected in this way. ⏎ - Whenever a friendly VESPID STINGWING operative (excluding DRONE) performs the Charge action, it must end the action within control range of the closest enemy operative it can unless you spend 1 of your Communion points. ⏎ - Whenever you would perform the Pick Up Marker or a mission action (excluding Breach and Operate Hatch) with a friendly VESPID STINGWING operative, you must also spend 1 of your Communion points to do so. ⏎ - Whenever a friendly VESPID STINGWING operative is shooting, you can spend 1 (and only 1) of your Communion points to re-roll one of your attack dice.
   - wahapedia.en＝Communion points are used to maintain the tactical focus of friendly VESPID STINGWING operatives. In the Ready step of each Strategy phase, you gain D3 Communion points, plus 1 if a friendly OVERSIGHT DRONE operative is in the killzone. Communion points are used as follows (OVERSIGHT DRONE operatives aren’t affected by the following): ⏎ Whenever a friendly VESPID STINGWING operative is performing the Shoot action, it can only target the closest enemy operative within 8" of it (excluding enemy operatives within control range of other friendly VESPID STINGWING operatives) unless you spend 1 of your Communion points. For weapons with the Blast and Torrent weapon rules, only the first target must be selected in this way. ⏎ Whenever a friendly VESPID STINGWING operative (excluding DRONE) performs the Charge action, it must end the action within control range of the closest enemy operative it can unless you spend 1 of your Communion points. ⏎ Whenever you would perform the Pick Up Marker or a mission action (excluding Breach and Operate Hatch) with a friendly VESPID STINGWING operative, you must also spend 1 of your Communion points to do so. ⏎ Whenever a friendly VESPID STINGWING operative is shooting, you can spend 1 (and only 1) of your Communion points to re-roll one of your attack dice.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（Neutron Charge）
   - site.en＝Neutron weapons are powered by radioactive crystals from the Vespids’ home world. The harmonic thrumming of Vespids’ wings resonates within the crystals to charge them. When unleashed, even heavy combat armour can barely protect against this atom-stripping energy charge. ⏎ Neutron weapons are any weapons that have the word ‘neutron’ in their name, e.g. neutron blaster, neutron grenade launcher, etc. Whenever a friendly VESPID STINGWING operative moves or uses FLY, its neutron weapons have the Piercing 1 weapon rule until the end of the turning point.
   - wahapedia.en＝Neutron weapons are any weapons that have the word ‘neutron’ in their name, e.g. neutron blaster, neutron grenade launcher, etc. Whenever a friendly VESPID STINGWING operative moves or uses FLY, its neutron weapons have the Piercing 1 weapon rule until the end of the turning point.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[2]|text`（Fly）
   - site.en＝The thrumming wings of the Vespids bear them aloft with speed and remarkable agility. ⏎ Whenever a friendly VESPID STINGWING operative performs an action in which it moves, it can FLY. If it does, don’t move it. Instead, remove it from the killzone and set it back up wholly within a distance equal to its Move stat (or 3" if it was a Dash) horizontally of its original location (in a killzone that uses the close quarters rules, e.g. Killzone: Tomb World, this distance cannot be measured over or through Wall terrain, and that operative cannot be set up on the other side of an access point – in other words it cannot FLY through an open hatchway). Note that it gains no additional distance when performing the Charge action. It must be set up in a location it can be placed, and unless it’s the Charge action, it cannot be set up within control range of an enemy operative.
   - wahapedia.en＝Whenever a friendly VESPID STINGWING operative performs an action in which it moves, it can FLY. If it does, don’t move it. Instead, remove it from the killzone and set it back up wholly within a distance equal to its Move stat (or 3" if it was a Dash) horizontally of its original location (in a killzone that uses the close quarters rules, e.g. Killzone: Tomb World, this distance cannot be measured over or through Wall terrain, and that operative cannot be set up on the other side of an access point – in other words it cannot FLY through an open hatchway). Note that it gains no additional distance when performing the Charge action. It must be set up in a location it can be placed, and unless it’s the Charge action, it cannot be set up within control range of an enemy operative.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。

#### 条目差异（2 处）

1. [missing_site] `operatives[1].abilities[waha:0]`（Evasive Drone）
   - 仅 wahapedia 有：Evasive Drone
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。
2. [missing_site] `operatives[5].abilities[waha:0]`（SKYTORCH ASSAULT）
   - 仅 wahapedia 有：SKYTORCH ASSAULT
   - 判定：site 缺该条目；不并入规范数据集，仅在此存档。


### void-dancer-troupe（数值 0／规则 0／文本 2／条目 0）

#### 文本不一致（2 处）

1. [wording] `faction_rules[0]|text`（Saedath）
   - site.en＝Void-dancer Troupes put on a performance as they attack from the Webway. A single player begins in the pivotal role, then the rest of the troupe progressively join in. ⏎ As a STRATEGIC GAMBIT in the first turning point, you must select an ALLEGORY (Epic or Melodrama below) for your kill team for the battle, and one friendly VOID-DANCER TROUPE operative to have the PIVOTAL ROLE for the battle. Whenever a friendly operative has the PIVOTAL ROLE, it has the ACCOLADE rule of your ALLEGORY for the battle. ⏎ As a STRATEGIC GAMBIT in each subsequent turning point, you can select one friendly VOID-DANCER TROUPE operative to gain the ACCOLADE rule of your ALLEGORY for the battle. ⏎ Once per turning point, when a friendly operative that has the PIVOTAL ROLE completes the performance of your ALLEGORY, you can select one friendly VOID-DANCER TROUPE operative to gain the ACCOLADE rule of your ALLEGORY for the battle. ⏎ Epic Performance: The operative incapacitates an enemy operative while fighting. Accolade: Whenever this operative is fighting, its melee weapons have the Balanced weapon rule. ⏎ Melodrama Performance: The operative incapacitates an enemy operative while shooting. Accolade: The operative’s ranged weapons have the Balanced weapon rule.
   - wahapedia.en＝As a STRATEGIC GAMBIT in the first turning point, you must select an ALLEGORY (Epic or Melodrama below) for your kill team for the battle, and one friendly VOID-DANCER TROUPE operative to have the PIVOTAL ROLE for the battle. Whenever a friendly operative has the PIVOTAL ROLE, it has the ACCOLADE rule of your ALLEGORY for the battle. ⏎ As a STRATEGIC GAMBIT in each subsequent turning point, you can select one friendly VOID-DANCER TROUPE operative to gain the ACCOLADE rule of your ALLEGORY for the battle. ⏎ Once per turning point, when a friendly operative that has the PIVOTAL ROLE completes the performance of your ALLEGORY, you can select one friendly VOID-DANCER TROUPE operative to gain the ACCOLADE rule of your ALLEGORY for the battle. ⏎ Epic ⏎ Performance: The operative incapacitates an enemy operative while fighting. ⏎ Accolade: Whenever this operative is fighting, its melee weapons have the Balanced weapon rule. ⏎ Melodrama ⏎ Performance: The operative incapacitates an enemy operative while shooting. ⏎ Accolade: The operative’s ranged weapons have the Balanced weapon rule.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（Harlequin’s Panoply）
   - site.en＝The tools of the Harlequins’ trade afford them additional mobility and make them highly difficult to target, enabling them to dodge away from piercing shots of plasma and melta fire. ⏎ Whenever an operative is shooting a friendly VOID-DANCER TROUPE operative, and no attack dice are retained as critical successes, worsen the x of the Piercing weapon rule by 1 (if any). Note that Piercing 1 would therefore be ignored. ⏎ Whenever a friendly VOID-DANCER TROUPE operative is climbing up, you can treat the vertical distance as 2" (regardless of how far the operative actually moves vertically). ⏎ Friendly VOID-DANCER TROUPE operatives can move within control range of enemy operatives (they must still start and end the move following all requirements for that move).
   - wahapedia.en＝Whenever an operative is shooting a friendly VOID-DANCER TROUPE operative, and no attack dice are retained as critical successes, worsen the x of the Piercing weapon rule by 1 (if any). Note that Piercing 1 would therefore be ignored. ⏎ Whenever a friendly VOID-DANCER TROUPE operative is climbing up, you can treat the vertical distance as 2" (regardless of how far the operative actually moves vertically). ⏎ Friendly VOID-DANCER TROUPE operatives can move within control range of enemy operatives (they must still start and end the move following all requirements for that move).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### warpcoven（数值 0／规则 0／文本 3／条目 0）

#### 文本不一致（3 处）

1. [wording] `equipment.faction[3]|text`（SORCEROUS SCROLLS）
   - site.en＝Once per battle, when a friendly WARPCOVEN SORCERER operative is activated or counteracts, you can select a different BOON OF TZEENTCH for it to have until the end of the battle (it loses any it previously had). It cannot be the same BOON OF TZEENTCH any other friendly operative has. Note that if you use this rule when a friendly operative counteracts and you select Echoes from the Warp, it can be used immediately to change the operative’s order during that counteraction.
   - wahapedia.en＝Once per battle, when a friendly WARPCOVEN SORCERER operative is activated or counteracts, you can select a different BOON OF TZEENTCH for it to have until the end of the battle (it loses any it previously had). It cannot be the same BOON OF TZEENTCH any other friendly operative has. Note that if you use this rule when a friendly operative counteracts and you select Echoes from the Warp, it can be used immediately to change the operative’s order.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[0]|text`（Boons of Tzeentch）
   - site.en＝Warpcoven Sorcerers are dedicated followers of Tzeentch, and have earned many great boons from their patron deity, from beneficial mutations to diabolical knowledge. ⏎ Whenever you select a SORCERER operative for the battle, you must select a BOON OF TZEENTCH (below) for it to have for the battle. You cannot select each BOON OF TZEENTCH more than once per battle. ⏎ Incorporeal Sight The empyric energies given off by living creatures can be sensed by the Sorcerers of the Thousand Sons. This operative’s ranged weapons have the Saturate weapon rule. Whenever this operative is shooting, enemy operatives cannot be obscured. ⏎ Time-Walk There are few greater boons than mastery over time itself. Add 1" to this operative’s Move stat. ⏎ Echoes from the Warp An ability to predict the future allows for stronger responses to enemy movement. Each time you counteract with this operative, you can first change its order. ⏎ Warp Swell An influx of warp power grants impetus to melee strikes. Add 1 to the Normal Dmg stat of this operative’s melee weapons. ⏎ Mutant Appendage Horrific though they may appear, additional limbs are useful indeed. Having an enemy operative within this operative’s control range doesn’t prevent it from performing the Pick Up Marker or mission actions. Once per activation, this operative can perform the Pick Up Marker, Place Marker or a mission action for 1 less AP. ⏎ Immaterial Flight The power of flight renders the recipient highly elusive. Once per turning point, when this operative is performing the Charge or Reposition action during its activation, it can FLY. If it does, don’t move it. Instead, remove it from the killzone and set it back up wholly within a distance equal to its Move stat horizontally of its original location. In a killzone that uses the close quarters rules (e.g. Killzone: Tomb World), this distance cannot be measured over or through Wall terrain, and that operative cannot be set up on the other side of an access point (in other words, it cannot FLY through an open hatchway). Note that it gains no additional distance when performing the Charge action. It must be set up in a location it can be placed, and unless it’s the Charge action, it cannot be set up within control range of an enemy operative. ⏎ Twist of Fate What greater boon than the ability to bend fate to one’s own will. This operative’s PSYCHIC ranged weapons have the Piercing Crits 1 weapon rule. ⏎ Astral Bombardment The truly blessed drink deeply of the Warp’s entropic power, wielding its destructive energies with abandon. Select one of this operative’s PSYCHIC ranged weapons. That weapon has the Devastating 1 weapon rule. If you select a doombolt, it has the 2" Devastating 2 weapon rule instead of Devastating 2. If you select firestorm or mindburn (SORCERER WARPFIRE), whenever that operative performs the Shoot action, select the Seek Light or Devastating 1 weapon rule for that weapon to have until the end of the action (it cannot have both). ⏎ Master of the Immaterium The gift of forbidden arcane knowledge grants the recipient terrible psychic power. Add 3" to the distance requirements of this operative’s PSYCHIC actions that have a distance requirement. Note that for the SORCERER TEMPYRION ’s Temporal Flux action, this boon only affects the distance in the first effect of that rule.
   - wahapedia.en＝Whenever you select a SORCERER operative for the battle, you must select a BOON OF TZEENTCH (below) for it to have for the battle. You cannot select each BOON OF TZEENTCH more than once per battle. ⏎ Incorporeal Sight ⏎ The empyric energies given off by living creatures can be sensed by the Sorcerers of the Thousand Sons. ⏎ This operative’s ranged weapons have the Saturate weapon rule. Whenever this operative is shooting, enemy operatives cannot be obscured. ⏎ Time-Walk ⏎ There are few greater boons than mastery over time itself. ⏎ Add 1" to this operative’s Move stat. ⏎ Echoes from the Warp ⏎ An ability to predict the future allows for stronger responses to enemy movement. ⏎ Whenever you counteract with this operative, you can change its order first. ⏎ Warp Swell ⏎ An influx of warp power grants impetus to melee strikes. ⏎ Add 1 to the Normal Dmg stat of this operative’s melee weapons. ⏎ Mutant Appendage ⏎ Horrific though they may appear, additional limbs are useful indeed. ⏎ Having an enemy operative within this operative’s control range doesn’t prevent it from performing the Pick Up Marker or mission actions. Once per activation, this operative can perform the Pick Up Marker, Place Marker or a mission action for 1 less AP. ⏎ Immaterial Flight ⏎ The power of flight renders the recipient highly elusive. ⏎ Once per turning point, when this operative is performing the Charge or Reposition action during its activation, it can FLY. If it does, don’t move it. Instead, remove it from the killzone and set it back up wholly within a distance equal to its Move stat horizontally of its original location. In a killzone that uses the close quarters rules (e.g. Killzone: Tomb World), this distance cannot be measured over or through Wall terrain, and that operative cannot be set up on the other side of an access point (in other words, it cannot FLY through an open hatchway). Note that it gains no additional distance when performing the Charge action. It must be set up in a location it can be placed, and unless it’s the Charge action, it cannot be set up within control range of an enemy operative. ⏎ Twist of Fate ⏎ What greater boon than the ability to bend fate to one’s own will. ⏎ This operative’s PSYCHIC ranged weapons have the Piercing Crits 1 weapon rule. ⏎ Astral Bombardment ⏎ The truly blessed drink deeply of the Warp’s entropic power, wielding its destructive energies with abandon. ⏎ Select one of this operative’s PSYCHIC ranged weapons. That weapon has the Devastating 1 weapon rule. If you select a doombolt, it has the 2" Devastating 2 weapon rule instead of Devastating 2. If you select firestorm or mindburn (SORCERER WARPFIRE), whenever that operative performs the Shoot action, select the Seek Light or Devastating 1 weapon rule for that weapon to have until the end of the action (it cannot have both). ⏎ Master of the Immaterium ⏎ The gift of forbidden arcane knowledge grants the recipient terrible psychic power. ⏎ Add 3" to the distance requirements of this operative’s PSYCHIC actions that have a distance requirement. Note that for the SORCERER TEMPYRION’s Temporal Flux action, this boon only affects the distance in the first effect of that rule.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[1]|text`（Astartes）
   - site.en＝These genetically modified superhumans are made for one purpose: war. ⏎ During each friendly HERETIC ASTARTES operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions and a soulreaper cannon or a warpflamer is selected for both, 1 additional AP must be spent for the second action. You cannot select the same PSYCHIC ranged weapon more than once per activation. ⏎ Each friendly WARPCOVEN HERETIC ASTARTES operative can counteract regardless of its order. When a friendly WARPCOVEN SORCERER counteracts, it can perform one extra 1AP action for free. The two actions must be different and cannot combine Fight and Shoot in the same counteraction.
   - wahapedia.en＝During each friendly HERETIC ASTARTES operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions and a soulreaper cannon or a warpflamer is selected for both, 1 additional AP must be spent for the second action. You cannot select the same PSYCHIC ranged weapon more than once per activation. ⏎ Each friendly WARPCOVEN HERETIC ASTARTES operative can counteract regardless of its order. Whenever a friendly WARPCOVEN SORCERER does, it can perform an additional 1AP action for free during that counteraction, but both actions must be different and you cannot perform a Fight and Shoot action during the same counteraction.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### wolf-scouts（数值 0／规则 0／文本 4／条目 0）

#### 文本不一致（4 处）

1. [wording] `equipment.faction[3]|text`（TALISMANIC TROPHIES）
   - site.en＝Whenever a friendly WOLF SCOUT operative (excluding FENRISIAN WOLF) that’s wholly within your STORM is fighting or retaliating, in the Resolve Attack Dice step, you can subtract 1 from the damage inflicted on it from one normal success.
   - wahapedia.en＝Whenever a friendly WOLF SCOUT operative (excluding FENRISIAN WOLF) that’s wholly within your STORM is fighting or retaliating, you can subtract 1 from the damage inflicted on it from one normal success.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[0]|text`（Elemental Storm）
   - site.en＝It is said by some battle-brothers that their Chapter’s Wolf Scouts take the storm with them. In many cases, these tempestuous upheavals truly are supernatural, called into being by accompanying Rune Priest Skjalds. At other times, Wolf Scouts skilfully time their hunts to coincide with local atmospheric phenomena or instigate them with arcane technologies. Wolf Scouts can operate for extended periods hidden by such storms; using the cover to mask their movements and confuse the senses of their prey, their enemies feel they are fighting the very elements themselves. ⏎ STRATEGIC GAMBIT. Remove your Storm marker from the killzone (if any), then place it in the killzone. Whenever an operative is wholly within 6" horizontally of your Storm marker, it’s wholly within your STORM. ⏎ Each friendly WOLF SCOUT operative can perform the Charge action while it has a Conceal order if it ends that action wholly within your STORM.
   - wahapedia.en＝STRATEGIC GAMBIT. Remove your Storm marker from the killzone (if any), then place it in the killzone. Whenever an operative is wholly within 6" horizontally of your Storm marker, it’s wholly within your STORM. ⏎ Each friendly WOLF SCOUT operative can perform the Charge action while it has a Conceal order if it ends that action wholly within your STORM.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[1]|text`（Hunting Astartes）
   - site.en＝Wolf Scouts are experienced Space Marines who are utterly lethal on the hunt. These genetically modified superhumans are merciless warriors capable of exploiting strange climatic events to conceal their approach. ⏎ During each friendly WOLF SCOUT operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions: ⏎ - 1 additional AP must be spent for the second action if both actions are using a plasma gun or plasma pistol. ⏎ - You cannot select two PSYCHIC ranged weapons. ⏎ Each friendly WOLF SCOUT operative can counteract regardless of its order. Whenever it does so wholly within your STORM, you can change its order first, or change its order instead of performing an action (for the latter, still treat it as having counteracted this turning point).
   - wahapedia.en＝During each friendly WOLF SCOUT operative’s activation, it can perform either two Shoot actions or two Fight actions. If it’s two Shoot actions: ⏎ 1 additional AP must be spent for the second action if both actions are using a plasma gun or plasma pistol. ⏎ You cannot select two PSYCHIC ranged weapons. ⏎ Each friendly WOLF SCOUT operative can counteract regardless of its order. Whenever it does so wholly within your STORM, you can change its order first, or change its order instead of performing an action (for the latter, still treat it as having counteracted this turning point).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `ploys.strategy[1]|text`（STORM’S BITE）
   - site.en＝Whenever a friendly WOLF SCOUT operative is fighting against an enemy operative that’s within your STORM, subtract 1 from the Atk stat of that enemy operative’s melee weapons (to a minimum of 3).
   - wahapedia.en＝Whenever a friendly WOLF SCOUT operative is fighting against an enemy operative that’s wholly within your STORM, subtract 1 from the Atk stat of that enemy operative’s melee weapons (to a minimum of 3).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### wrecka-krew（数值 0／规则 0／文本 5／条目 0）

#### 文本不一致（5 处）

1. [wording] `equipment.faction[3]|text`（GLYPHS）
   - site.en＝When this item of equipment is selected, also select the Waaagh! or Destruction strategy ploy. The first time you would use that ploy during the battle, it costs you 0CP; whenever you would use it thereafter, it costs you 0CP if you have any Wrecka point s.
   - wahapedia.en＝When this item of equipment is selected, also select the Waaagh! or Destruction strategy ploy. The first time you would use that ploy during the battle, it costs you 0CP; whenever you would use it thereafter, it costs you 0CP if you have any Wrecka points.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[0]|text`（Wrecka Rampage）
   - site.en＝The sound of explosions, the acrid stench of smoke and the screams of battle drive Wrecka Krews forwards to ever more destructive acts. ⏎ Whenever a friendly WRECKA KREW operative is shooting, fighting or retaliating, in the Roll Attack Dice step: ⏎ - For each attack dice result of 6 you retain, you gain one Wrecka point. ⏎ - You can spend up to 2 of your Wrecka points (unless it’s a BOMB SQUIG, then you cannot spend any). For each point you spend this way, retain one of your fails as a normal success instead of discarding it. ⏎ You cannot have more than 6 Wrecka points at once. You can gain and spend Wrecka points during the same action and can do so in an order of your choice, unless you started the action with 6, in which case you can only spend them.
   - wahapedia.en＝Whenever a friendly WRECKA KREW operative is shooting, fighting or retaliating, in the Roll Attack Dice step: ⏎ For each attack dice result of 6 you retain, you gain one Wrecka point. ⏎ You can spend up to 2 of your Wrecka points (unless it’s a BOMB SQUIG, then you cannot spend any). For each point you spend this way, retain one of your fails as a normal success instead of discarding it. ⏎ You cannot have more than 6 Wrecka points at once. You can gain and spend Wrecka points during the same action and can do so in an order of your choice, unless you started the action with 6, in which case you can only spend them.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[1]|text`（Tanked Up）
   - site.en＝Wrecka Krews are empowered by the thrill of explosive combat, lending them fresh impetus as they undertake their murderous rampages. ⏎ The first time a friendly WRECKA KREW operative (excluding BOMB SQUIG) that has an Engage order performs either the Charge, Shoot or Fight action (excluding Guard) during each of its activations / counteractions, add 1 to its APL stat until the start of its next activation.
   - wahapedia.en＝The first time a friendly WRECKA KREW operative (excluding BOMB SQUIG) that has an Engage order performs either the Charge, Shoot or Fight action (excluding Guard) during each of its activations/counteractions, add 1 to its APL stat until the start of its next activation.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `operatives[1].abilities[3]|text`（Expendable）
   - site.en＝This operative is ignored for your opponent’s kill / elimination op (when it’s incapacitated, and when determining your starting number of operatives). It’s also ignored for victory conditions and scoring VPs if either require operatives to ‘escape’, ‘survive’ or be incapacitated by enemy operatives (if it escapes/survives/is incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.).
   - wahapedia.en＝This operative is ignored for your opponent’s kill/elimination op (when it’s incapacitated, and when determining your starting number of operatives). It’s also ignored for victory conditions and scoring VPs if either require operatives to ‘escape’, ‘survive’ or be incapacitated by enemy operatives (if it escapes/survives/is incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
5. [wording] `ploys.firefight[0]|text`（JUST A SCRATCH）
   - site.en＝Use this fire fight ploy when an attack dice inflicts Normal Dmg on a friendly WRECKA KREW operative (excluding BOMB SQUIG). Ignore that inflicted damage.
   - wahapedia.en＝Use this firefight ploy when an attack dice inflicts Normal Dmg on a friendly WRECKA KREW operative (excluding BOMB SQUIG). Ignore that inflicted damage.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### wyrmblade（数值 0／规则 0／文本 3／条目 0）

#### 文本不一致（3 处）

1. [wording] `faction_rules[0]|text`（Familiar Territory）
   - site.en＝Genestealer Cults infiltrate all stratas of Imperial society, accumulating knowledge of transit routes, passageways and hidden tunnels by which they may outmanoeuvre their foes. ⏎ When setting up a WYRMBLADE kill team before the battle, one third of your kill team can be set up in HIDING: place them to one side instead of in the killzone. CULT AGENT operatives cannot be set up in HIDING. ⏎ In the Firefight phase, friendly WYRMBLADE operatives set up in HIDING are activated as normal. When you do, you can either expend that operative or have it emerge. If it emerges, set it up in the killzone in a location it can be placed as follows (it’s no longer set up in HIDING): ⏎ - Wholly within 6" of your drop zone. ⏎ - More than 6" from enemy operatives. ⏎ - With an order of your choice. ⏎ The operative is treated as performing the Reposition action (spend the AP accordingly), then continue its activation as normal. If the operative is a WARRIOR, ignore its Group Activation rule. Friendly operatives still in HIDING at the end of the second turning point are incapacitated.
   - wahapedia.en＝When setting up a WYRMBLADE kill team before the battle, one third of your kill team can be set up in HIDING: place them to one side instead of in the killzone. CULT AGENT operatives cannot be set up in HIDING. ⏎ In the Firefight phase, friendly WYRMBLADE operatives set up in HIDING are activated as normal. When you do, you can either expend that operative or have it emerge. If it emerges, set it up in the killzone in a location it can be placed as follows (it’s no longer set up in HIDING): ⏎ Wholly within 6" of your drop zone. ⏎ More than 6" from enemy operatives. ⏎ With an order of your choice. ⏎ The operative is treated as performing the Reposition action (spend the AP accordingly), then continue its activation as normal. If the operative is a WARRIOR, ignore its Group Activation rule. Friendly operatives still in HIDING at the end of the second turning point are incapacitated.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（Cult Agent）
   - site.en＝The Patriarch’s chosen agents are seeded throughout the Cult’s forces, providing guidance and motivation to the faithful. ⏎ Whenever an operative is shooting a friendly WYRMBLADE CULT AGENT operative: ⏎ - Ignore the Piercing and Saturate weapon rules. ⏎ - If you can retain any cover saves, you can retain one additional cover save, or you can retain one cover save as a critical success instead. This isn’t cumulative with improved cover saves from Vantage terrain.
   - wahapedia.en＝Whenever an operative is shooting a friendly WYRMBLADE CULT AGENT operative: ⏎ Ignore the Piercing and Saturate weapon rules. ⏎ If you can retain any cover saves, you can retain one additional cover save, or you can retain one cover save as a critical success instead. This isn’t cumulative with improved cover saves from Vantage terrain.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `faction_rules[2]|text`（Cult Ambush）
   - site.en＝When the Day of Ascension arrives, the Cult strike as one, catching their foes unawares with lethal ambushes and surprise assaults. ⏎ Whenever a friendly WYRMBLADE operative is shooting or fighting during its activation, if its order was changed from Conceal to Engage at the start of that activation, or it wasn’t visible to enemy operatives at the start of that activation, that friendly operative’s weapons have the Ceaseless weapon rule.
   - wahapedia.en＝Whenever a friendly WYRMBLADE operative is shooting or fighting during its activation, if its order was changed from Conceal to Engage at the start of that activation, or it wasn’t visible to enemy operatives at the start of that activation, that friendly operative’s weapons have the Ceaseless weapon rule.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。


### xv26-stealth-battlesuits（数值 0／规则 0／文本 5／条目 0）

#### 文本不一致（5 处）

1. [wording] `faction_rules[0]|text`（Kauyon）
   - site.en＝Of all the principal martial philosophies revered by the Fire caste, Kauyon is the oldest, and is greatly favoured by kill teams of XV26 Stealth Battlesuits. Roughly translated as the patient hunter, Kauyon’s tenets emphasise luring the enemy into overreaching before striking at them with coordinated fury. Shas’vres who are expert in this strategy employ multiple mobile assets, layers of contingencies and delaying tactics to draw foes into ambushes or corral them into preprepared fire boxes. ⏎ Whenever a friendly XV26 STEALTH BATTLESUIT operative is shooting an enemy operative, its ranged weapons have the Accurate X weapon rule. X is determined by that enemy operative’s location. ⏎ ENEMY OPERATIVE LOCATION ACCURATE X Within 3" of your territory Accurate 1 Within your territory Accurate 2 Within 3" of your drop zone Accurate 3
   - wahapedia.en＝Whenever a friendly XV26 STEALTH BATTLESUIT operative is shooting an enemy operative, its ranged weapons have the Accurate X weapon rule. X is determined by that enemy operative’s location. ⏎ ENEMY OPERATIVE LOCATION ⏎ ACCURATE X ⏎ Within 3" of your territory ⏎ Accurate 1 ⏎ Within your territory ⏎ Accurate 2 ⏎ Within 3" of your drop zone ⏎ Accurate 3
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
2. [wording] `faction_rules[1]|text`（Stealth Fields）
   - site.en＝Integral stealth field generators are built into each veteran’s XV26 battlesuit and the specialised drones that accompany them. The camouflaging fields they project mask a team’s operatives, allowing them to move through hazardous territory while evading detection. ⏎ Whenever a friendly XV26 STEALTH BATTLESUIT operative has a Conceal order, it cannot be visible to enemy operatives more than 3" from it (this takes precedence over all other rules). ⏎ Whenever a friendly XV26 STEALTH BATTLESUIT operative has a Conceal order, it can perform the Fall Back action for 1 less AP.
   - wahapedia.en＝Whenever a friendly XV26 STEALTH BATTLESUIT operative has a Conceal order, it cannot be visible to enemy operatives more than 3" from it (this takes precedence over all other rules). ⏎ Whenever a friendly XV26 STEALTH BATTLESUIT operative has a Conceal order, it can perform the Fall Back action for 1 less AP.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
3. [wording] `operatives[6].abilities[1]|text`（Drone）
   - site.en＝This operative cannot perform any actions other than Charge, Dash, Fall Back, Fight, Photon Grenade Launcher, Reposition and Shoot. Whenever determining control of an objective marker, treat this operative’s APL stat as 1 lower. Note this isn’t a change to its APL stat, so any changes are cumulative with this. This operative cannot use any weapons that aren’t on its datacard. Whenever determining what’s visible to this operative, the round disc at the top of the miniature is its head. This operative is ignored for your opponent’s kill/ elimination op (when it’s incapacitated, and when determining your starting number of operatives). It’s also ignored for victory conditions and scoring VPs if either require operatives to ‘ escape ’, ‘survive’ or be incapacitated by enemy operatives (if it escapes/survives/is incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.).
   - wahapedia.en＝This operative cannot perform any actions other than Charge, Dash, Fall Back, Fight, Photon Grenade Launcher, Reposition and Shoot. Whenever determining control of an objective marker, treat this operative’s APL stat as 1 lower. Note this isn’t a change to its APL stat, so any changes are cumulative with this. This operative cannot use any weapons that aren’t on its datacard. Whenever determining what’s visible to this operative, the round disc at the top of the miniature is its head. This operative is ignored for your opponent’s kill/elimination op (when it’s incapacitated, and when determining your starting number of operatives). It’s also ignored for victory conditions and scoring VPs if either require operatives to ‘escape’, ‘survive’ or be incapacitated by enemy operatives (if it escapes/survives/is incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
4. [wording] `operatives[7].abilities[0]|text`（Drone）
   - site.en＝This operative cannot perform any actions other than Charge, Dash, Fall Back, Fight, Reposition and Shoot. Whenever determining control of an objective marker, treat this operative’s APL stat as 1 lower. Note this isn’t a change to its APL stat, so any changes are cumulative with this. This operative cannot use any weapons that aren’t on its datacard. Whenever determining what’s visible to this operative, the round disc at the top of the miniature is its head. This operative is ignored for your opponent’s kill/ elimination op (when it’s incapacitated, and when determining your starting number of operatives). It’s also ignored for victory conditions and scoring VPs if either require operatives to ‘ escape ’, ‘survive’ or be incapacitated by enemy operatives (if it escapes/survives/is incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.).
   - wahapedia.en＝This operative cannot perform any actions other than Charge, Dash, Fall Back, Fight, Reposition and Shoot. Whenever determining control of an objective marker, treat this operative’s APL stat as 1 lower. Note this isn’t a change to its APL stat, so any changes are cumulative with this. This operative cannot use any weapons that aren’t on its datacard. Whenever determining what’s visible to this operative, the round disc at the top of the miniature is its head. This operative is ignored for your opponent’s kill/elimination op (when it’s incapacitated, and when determining your starting number of operatives). It’s also ignored for victory conditions and scoring VPs if either require operatives to ‘escape’, ‘survive’ or be incapacitated by enemy operatives (if it escapes/survives/is incapacitated, determining how many operatives must escape/survive/be incapacitated, etc.).
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。
5. [wording] `ploys.firefight[1]|text`（ENGAGE JET PACK）
   - site.en＝Use this firefight ploy when a friendly XV26 STEALTH BATTLESUIT operative (excluding DRONE) is activated or counteracts. Until the end of that activation / counteraction, you can ignore the vertical distance it moves during one climb and one drop.
   - wahapedia.en＝Use this firefight ploy when a friendly XV26 STEALTH BATTLESUIT operative (excluding DRONE) is activated or counteracts. Until the end of that activation/counteraction, you can ignore the vertical distance it moves during one climb and one drop.
   - 判定：措辞差异，不影响数值（合并取 site 版并另存 wahapedia 版）。

