# kt_buffs —— 强化登记表格式（kt-buff/1）

> 给"自动注入"用的数据层。每条＝一条**会影响射击序列**的规则（攻方或守方），带原文逐字、适用对象、条件谓词、结构化效果、投入档。
> 用户只说"谁、用哪把枪、打谁、战况如何"，程序靠这张表自己找出全部适用强化，按投入档分层出数。

## 三条原则

1. **原文即数据**：`text_en` 必须从 `kt_data/site/teams/<slug>.json`（或核心规则、杀伤区存档）**逐字复制**，不许改写、不许省略、不许翻译后再抄。
2. **只登记影响射击序列的规则**：改命中骰、防御骰、伤害、可选目标合法性、射击次数、或武器规则的才建条目。只影响近战、移动、APL、部署、任务的，在文件末尾 `not_for_shooting` 里记一行（名字＋一句为什么），不建条目。
3. **拿不准就标歧义**：`"ambiguity": true`，并在 `notes` 里把两种读法都写出来，取**最贴字面**的那种写进 `effect`。不许自行裁定。
4. **战前选派要显式**：装备、战团战术、条令、特工配装选项这类依赖战前选择的规则，条目必须填 `choice`，只写在 `notes` 里不算。否则程序会把所有选项同时当成已选。

## 文件

| 文件 | 内容 |
|---|---|
| `kt_buffs/<slug>.json` | 一支小队一个文件 |
| `kt_buffs/universal.json` | 通用：指挥重掷、弹药库、烟雾手雷、手雷武器等 |
| `kt_buffs/core.json` | 核心规则里的位置条款：制高点、隐蔽与掩体的可选性 |
| `kt_buffs/killzone_armageddon.json`、`kt_buffs/killzone_volkus.json` | 杀伤区条款 |
| `kt_buffs/_fixtures/` | 测试夹具，不参与正式计算 |

## 小队文件骨架

```json
{
  "schema_version": "kt-buff/1",
  "team": "legion-of-the-damned",
  "shoot_count": {
    "n": 2,
    "applies": null,
    "text_en": "This operative can perform either two Shoot actions or two Fight actions. …",
    "anchor": "kt_data/site/teams/legion-of-the-damned.json#/faction_rules/0",
    "note": "至少一发射击必须用爆矢手枪或爆矢枪"
  },
  "entries": [],
  "not_for_shooting": [{"name_en": "…", "why": "只影响近战"}]
}
```

`shoot_count`＝每激活能执行几次射击动作。这是各队的阵营条款（阿斯塔特双射且至少一发用爆矢手枪或爆矢枪；凡人队默认单射），从阵营规则原文取；没有这种条款就是 `"n": 1`，`text_en` 与 `anchor` 填 null。`shoot_count.applies` 用条目的五键对象形状（见"applies"一节），不限就填 null。`shoot_count` 也可以带 `when`（与条目同一套谓词），条件不成立时按单射算——例如"本次激活没移动过才双射"。

`shoot_count_overrides`（可选，小队文件顶层）：某些特工的射击次数与全队不同时用。是列表，程序按顺序取第一条 `applies` 命中的：

```json
"shoot_count_overrides": [
  {"n": 2, "applies": {"operative": ["wyrmblade:gunslinger"], "keywords_any": null,
                       "weapon_kind": "any", "weapon_name_any": null, "weapon_rule_any": null},
   "text_en": "This operative can perform two Shoot actions during its activation.", "anchor": "…", "note": "…"}
]
```

这类规则**不要登记成条目**。每一项可以带 `when`（与条目同一套谓词），条件全真才生效，例如"死焰等级 3 级以上才双射""3 寸内有可见地精才双射"。

`shoot_count` 与 `shoot_count_overrides` 的每一项都可以带 `weapon_applies`（只用武器相关的键：`weapon_kind`、`weapon_name_any`、`weapon_name_none`、`weapon_rule_any`、`weapon_source`）：所选武器必须满足它才按 n 次算，否则按 1 次。对应原文"两次都必须用某类武器"或"至少一发用某类武器"——同武器双射时，所选武器就得是那一类。

通用、核心、杀伤区文件把 `"team"` 换成 `"scope": "universal" | "core" | "killzone"`，没有 `shoot_count`。

## 条目字段

| 字段 | 必填 | 说明 |
|---|---|---|
| `id` | 是 | `<slug>:<小写短名>`，全库唯一 |
| `source` | 是 | `type`∈`operative_ability` `faction_rule` `strategy_ploy` `firefight_ploy` `equipment` `universal` `core` `killzone`；`name_en`、`name_zh`；`anchor`＝出处（数据集里的 JSON 路径，或存档文件名＋行号） |
| `text_en` | 是 | 原文逐字 |
| `side` | 是 | `attacker`（我方射击时生效）或 `defender`（我方被射击时生效） |
| `affects` | 是 | `shooting`（已建效果）；`melee`、`non_damage`、`legality` 只列不算 |
| `applies` | 是 | 适用对象过滤，见下 |
| `when` | 是 | 条件谓词列表，**全部为真**才适用；无条件就写 `[]` |
| `effect` | 是（`affects: shooting` 时） | 结构化效果，见下 |
| `variants` | 否 | 互斥变体：`[{"when": [...], "effect": {...}, "note": "..."}]`。第一个条件全真的变体取代 `effect`；都不真则用 `effect`。**与非空基 `effect` 并存时必须显式 `"base_fallback": true`**（56，确认"变体皆不真→回退基效果"是有意设计，否则 `--validate` 报错） |
| `base_fallback` | 否 | `true`＝确认"variants 与非空基 effect 并存、变体皆不真时回退基效果"是有意设计（"默认＋升级 instead/also"型条目用） |
| `setup` | 否 | 前置动作的条目 id（可以是一个字符串，也可以是 id 列表——标记有多个来源时）。条件依赖某种标记，而标记要靠队友或本特工先做一个动作时填 |
| `choice` | 否 | **依赖战前选派时必填**：`{"group": "…", "name": "…", "prompt": "…"}`。`group` 标明是哪一类选择（`equipment` 装备四选、`chapter_tactic` 战团战术择二、`combat_doctrine` 条令择一、`operative_option` 特工配装等），`name` 是这一项的短名。程序不会把带 `choice` 的条目自动套进"常驻"或"全部可叠加"，必须由用户用 `--selected` 点名；没点名时在"需要你确认的前提"里逐条问，并给出"若已选派"的数值 |
| `tier` | 是 | `T0`~`T4`，见下 |
| `duration` | 否 | 生效持续到什么时候，只在原文写明时才填：`activation`（到激活结束）、`turning_point`（到转折点结束）、`battle`（整场）。不填时由程序判断：**战略计谋默认到转折点结束**（核心规则，双射两发都算）；其余条目看 `cost.limit`——限次的（每转折点一次、每场一次）只作用于**一发**，双射时另一发不算；不限次的（状态持续型、常驻）每个射击序列各自生效，双射两发都算。原文写 "until the end of the activation" 之类就填对应的值 |
| `cost` | 是 | `{"cp": 0, "ap": 0, "limit": "..."}`；`limit` 用中文写限次，如"每个转折点一次""每场一次""不限" |
| `timing` | 是 | 一句中文，写触发时点，如"执行射击动作时""被选为目标时" |
| `ambiguity` | 否 | 有歧义填 `true` |
| `notes` | 否 | 中文备注：歧义的两读、不建模的部分（如多目标溅射）、与通用条款的联动 |

`name_zh`：专名优先用数据集里的 `zh`；数据集没有就填 null。`timing`、`notes`、`cost.limit` 里的**通用规则词必须用术语硬规范**：反应、特工、转折点、战略计谋、交火计谋、战略诡计、重新部署、冲刺、撤退、失能、制高点、不懈、均衡、惩戒、严酷、索敌（轻型）、战术手雷、爆破手雷。**禁用**：乘隙、干员、回合点、疾行、撤离、放倒、伏击台、无休止、惩罚、严重、寻敌光、效用雷、爆炸雷、杀伤雷、转移。

## applies（适用对象）

```json
{"operative": null, "keywords_any": null, "weapon_kind": "ranged",
 "weapon_name_any": ["boltgun", "bolt pistol"], "weapon_rule_any": null}
```

- `operative`：特工 id 列表（如 `["kasrkin:gunner"]`）；`null`＝全队。
- `keywords_any`：特工关键词任一命中即适用（如 `["LEADER"]`）；`null`＝不限。
- `weapon_kind`：`ranged`、`melee`、`any`。
- `weapon_name_any`：武器英文名包含任一子串即适用（不分大小写）；`null`＝不限。
- `weapon_name_none`（可选）：武器英文名包含任一子串就**不**适用，用来排除带同名前缀的武器（如排除 Stalker 版、Custom 版）；`null`＝不排除。
- `weapon_rule_any`：按规则基名匹配（`Heavy (Reposition only)` 的基名是 `heavy`，`Lethal 5+` 是 `lethal`）；可以写 `"x Devastating"`，表示任何带距离前缀的毁灭（如 `1" Devastating 1`），普通的 `devastating` 不含它；`null`＝不限。
- `weapon_source`（可选）：`datacard`（数据卡上的武器）或 `universal`（通用装备带的武器，如手雷）；`null` 或不写＝不限。
- `operative` 里可以写数据集里的特工 id，站点格式（`slug:序号`）与规范格式（`slug:短名`）都认。
- 守方条目里，`operative`、`keywords_any` 指的是**被射击的特工**；`weapon_*` 没有意义，填 `null`、`weapon_kind: "any"`。

## when（条件谓词）

任何谓词都可以带 `prompt`（一句中文问句）：用户没提供对应输入时，程序用它提问。

| `k` | 参数 | 含义 |
|---|---|---|
| `flag` | `name`，可选 `prompt` | 一个具名战况开关。标准名见下；自定名必须带 `prompt`（一句中文问句） |
| `target_order` | `v`：`engage` 或 `conceal` | 目标的命令 |
| `target_in_cover` | `v`：真或假 | 目标在掩体中 |
| `target_cover_terrain` | `v`：`light` 或 `heavy` | 目标借以作掩体的地形类型 |
| `target_obscured` | `v`：真或假 | 目标被遮挡 |
| `target_lower_by_min` | `v`：英寸 | 目标比射手至少低多少寸 |
| `target_within` | `v`：英寸 | 目标与射手距离不超过多少寸 |
| `range_max` / `range_min` | `v`：英寸 | 射击距离不超过或不低于多少寸（**含等号**） |
| `range_gt` / `range_lt` | `v`：英寸 | 射击距离严格大于或严格小于多少寸（原文写 more than、less than 时用这两个） |
| `target_keyword_any` | `v`：关键词列表 | 目标的关键词任一命中 |
| `target_token` | `name` | 目标身上有某种标记（如被扫描、被标记） |
| `target_cannot_retain_cover_save` | 无 | 目标因任何原因不能保留掩体豁免 |
| `target_near_attacker_team` | `v`：英寸，可选 `keywords_any` | 目标在攻方队伍任一特工的多少寸内（且对该特工可见）；`keywords_any` 限定只算带这些关键词的友军 |
| `target_in_attacker_territory` | 无 | 目标在攻方的领土内 |
| `friendly_within` | `keywords_any`，`v`：英寸，可选 `keywords_none`、`operative`、`visible` | 射手多少寸内有友军，关键词任一命中（不含射手自己）；`keywords_none` 用来排除带某些关键词的友军（如排除地精）；`operative` 按特工 id 精确点名友军（如 `["hunter-clade:alpha"]`，40）；**可见性按原文**（23）：默认不要求可见，仅当原文写明可见时加 `"visible": true`。命令行对应 `--friendlies "关键词:寸,..."`——一段可用 `+` 带多个关键词表示同一名友军（`"ALPHA+VANGUARD:3"`），或直接给特工 id（`"hunter-clade:alpha:3"`） |
| `resource` | `name`，`min`，可带 `prompt` | 某种可累计的资源至少有多少（如恨意点数、死焰等级、储罐档位）；用户用 `--res 名=值` 提供；没提供时进待确认，问"是否至少 min" |
| `tp_min` / `tp_max` | `v` | 转折点编号的范围 |
| `custom` | `name`，`prompt` | 以上都表达不了的条件，必须带中文问句 |

**标准战况开关名**（`flag` 的 `name`，尽量用这些，别自造同义词）：
`charged`（本次激活冲锋过）、`moved`（本次激活移动过）、`did_not_move`（本次激活没移动过）、`dashed`（本次激活只冲刺过）、`repositioned`（本次激活执行过重新部署）、`engage_order`、`conceal_order`、`on_vantage`（射手在制高点）、`injured`（射手已重创）、`materialised`（本次激活入场落位）、`target_on_vantage`、`target_in_smoke`（目标完全在烟雾区域内）、`attacker_in_smoke`。

## effect（结构化效果）

攻方（`side: attacker`）：

| 键 | 值 | 映射到引擎 |
|---|---|---|
| `add_rules` | `["saturate"]`、`[{"rule":"lethal","x":5}]`、`[{"rule":"piercing","x":1}]`、`[{"rule":"piercing_crits","x":1}]`、`[{"rule":"devastating","x":2}]`、`[{"rule":"accurate","x":1}]`、`["relentless"]`、`["ceaseless"]`、`["balanced"]`、`["severe"]`、`["rending"]`、`["punishing"]`、`["brutal"]` | 同名武器规则 |
| `remove_rules` | 规则名列表，如 `["heavy"]`、`["range"]` | 去掉武器自带的规则或限制（合法性层）；可写 `heavy`、`range` |
| `reroll_one` | 整数 | 额外的单骰重投次数 |
| `dmg_add` | `{"normal": 1, "crit": 0}` | 伤害平加 |
| `crit_d3` | `"strike"` 或 `"retention"` | 暴击额外 D3 |
| `hit_improve` | 整数 | 命中值改善 |
| `attack_add` | 整数 | 攻击骰加值 |
| `ignore_obscured` | `true` | 射击时目标不会被遮挡 |
| `seek` / `seek_light` | `true` | 选目标时对方不能用地形或轻型地形作掩体（可选目标合法性；不剥掩体豁免） |
| `can_shoot_concealed` | `true` | 隐蔽命令下也能射击 |
| `promote_crit` | `true` | 一颗普成保留为暴成（条目条件成立时） |
| `salvage_fail_on_two_fails` | `true` | 掷出两颗以上失败骰时，弃一颗、另一颗保留为普成 |
| `deny_defence_rerolls` | `true` | 我方射击时，对方不能重投防御骰 |
| `ignore_injured` | `true` | 无视自身重创带来的命中值恶化 |

守方（`side: defender`）：

| 键 | 值 | 映射到引擎 |
|---|---|---|
| `cover_save_add` | 整数 | 多保留几个掩体豁免 |
| `cover_save_crit` | `true` | 把一个掩体豁免留成暴击成功 |
| `cover_improve_choice` | `"crit_or_extra"` | 守方二选一：留成暴击成功或多留一个（程序两种都算取对守方更好的） |
| `def_reroll` | `"one"`、`"fails"` 或 `"one_result"` | 重投一颗失败的、全部失败的、或同一结果的任意颗防御骰 |
| `def_promote_crit` | `true` | 掷防御骰后把一颗防御普成保留为暴成 |
| `deny_attacker_reroll_results` | 点数列表，如 `[1]` | 对方攻击骰掷出这些点数的不能重投 |
| `attacker_sixes_forced_reroll` | `true` | 对方攻击骰掷出 6 必须重投 |
| `save_add` | 整数 | 豁免改善 |
| `pierce_only_on_crit` | `true` | 对方武器只在保留到暴成时才有穿刺 |
| `ignore_pierce_saturate` | `true` | 无视对方的穿刺与饱和 |
| `cannot_be_obscured` | `true` | 被射击时不会被遮挡（对方不吃遮挡惩罚） |
| `dmg_reduce` | `[{"when":"normal"|"crit"|"any","min_dmg":3,"amount":1,"scope":"first"|"each","chance":"5+"}]` | 逐颗条件减伤；`chance` 可选，写上则每颗符合的骰掷一颗 D6，达到才减 |
| `counts_as_obscured` | `true` | 被射击时视为被遮挡，对方吃遮挡惩罚 |
| `deny_attacker_rerolls` | `true` | 对方的攻击骰不能重投 |
| `attacker_hit_worsen` | 整数 | 对方命中值变差 |
| `crit_damage_as_normal` | `true` | 对方的暴击按普伤结算 |
| `ignore_pierce` | `true` | 无视对方的穿刺与穿暴（饱和照常） |
| `attacker_pierce_worsen` | 整数 | 对方的穿刺与穿暴各减该值，最低 0 |
| `ignore_saturate` | `true` | 无视对方的饱和（掩体豁免照留） |
| `attacker_attack_worsen` | 整数 | 对方武器的攻击骰数减该值（最低 1 颗） |
| `dmg_cap` | 整数 | 每次射击动作对该特工造成的总伤害上限 |
| `def_crit_threshold` | 整数，如 5 | 防御骰掷出该点数以上即算暴成 |
| `def_salvage_fail_on_two_fails` | `true` | 掷出两颗以上失败的防御骰时，弃一颗、另一颗保留为普成 |
| `counts_as_in_cover` | `"light"` 或 `"heavy"` | 该特工视为借这一类地形处于掩体中（得到一个掩体豁免）；本来就在掩体中则无变化；会被索敌（轻型）或制高点反制 |
| `one_crit_as_normal` | `true` | 每段序列第一颗砍穿的暴击改按普伤结算（守方的限次规则） |
| `ignore_injured` | `true` | **守方条目**：本条的命中恶化（`attacker_hit_worsen`）与射手重创**不叠加**（16）——重创的 +1 已计入时本条只补差额，总恶化恒 max(本条恶化, 1)。原文写 "this isn't cumulative with being injured" 类条款用这个键，不要再用 notes 写"适用时不传 injured" |

"整颗忽略某次伤害"用 `dmg_reduce` 的 `amount: 99` 约定表达（引擎每颗伤害下限为 0，等价于整颗不算）。

"已重创的特工命中值恶化 1"是核心规则，由程序直接处理，**不要登记成条目**（否则会双重恶化）；无视重创的规则用攻方的 `ignore_injured`。

守方的 `cover_save_add`、`cover_save_crit`、`cover_improve_choice` 只在目标本来就能保留至少一个掩体豁免时生效（被饱和剥光、或不在掩体中时无效）——这些规则的原文都写着 "if you can retain any cover saves"。条目原文另有说法时在 `notes` 写明。

变体（`variants`）挂在条目之下：条目级的 `when` 是所有变体的**共同前提**，只对某一个变体成立的条件要放进那个变体自己的 `when`，不要放在条目级。多个变体条件同时成立时取第一个，所以更具体的变体排在前面。

**只列不算的效果**（写进 `notes`，不进 `effect`）：洪流、爆炸及其次要目标；溅射型的带距离毁灭；晕眩、震撼；限定次数；APL 增减；改变命令或位置；把某颗骰的伤害设为固定值；替换序列中的一颗骰。

带距离前缀的毁灭（如 `1" Devastating 1`）：对主目标照常记 `devastating`，溅射写进 `notes`。

**已撤卡特工（程序侧契约，57）**：数据集 operative 级字段 `"withdrawn": true`（kt-override/1
覆盖层允许写字符串 `"true"`；程序按真值兼容布尔与字符串）＋可选 `"withdrawn_note"`。
`kt_calc --atk/--def` 命中即拒绝计算并提示 note；登记表不需为此建条目。

## tier（投入档）

| 档 | 含义 | 例 |
|---|---|---|
| `T0` | 常驻：武器词条、无条件能力、阵营规则 | 数据卡上的无条件能力 |
| `T1` | 站位条件 | 在制高点；3 寸内有友军领袖；目标在掩体中 |
| `T2` | 本特工的限次资源与额外动作；**战略诡计也归这一档**（不花 CP，按转折点限次） | 每转折点一次的能力、装备、本特工 1AP 独特动作、战略诡计 |
| `T3` | CP 计谋 | 战略计谋、交火计谋、指挥重掷（核心规则默认 1CP） |
| `T4` | 需要其他特工先行动 | 队友先用独特动作扫描或标记目标；队友本转折点先射击过同一目标 |

同一个条目既有站位条件又要花 CP 时取**更高**的档。

## 叠加（由程序执行，登记时不用管）

- 同名武器规则不叠加；带数值的取一（程序取对攻方更有利的）。
- 多条精准按精准 2。
- 重投互斥：每颗骰整个序列最多重投一次。
- 多条同时生效时择优。
- 掩体豁免的改善不叠加：制高点的改善与驻防碉堡的改善不叠加。

## 示例一：攻方装备（咒缚军团）

```json
{
  "id": "legion-of-the-damned:gheist-shells",
  "source": {"type": "equipment", "name_en": "GHEIST SHELLS", "name_zh": "幽魂子弹",
             "anchor": "kt_data/site/teams/legion-of-the-damned.json#/equipment/faction/0"},
  "text_en": "Once per turning point, when a friendly LEGION OF THE DAMNED operative is performing the Shoot action with a boltgun or bolt pistol, you can use this rule. If you do, until the end of the action, that weapon has the Saturate and 1\" Devastating 1 weapon rules.",
  "side": "attacker", "affects": "shooting",
  "applies": {"operative": null, "keywords_any": null, "weapon_kind": "ranged",
              "weapon_name_any": ["boltgun", "bolt pistol"], "weapon_rule_any": null},
  "when": [],
  "effect": {"add_rules": ["saturate", {"rule": "devastating", "x": 1}]},
  "tier": "T2", "cost": {"cp": 0, "ap": 0, "limit": "每个转折点一次"},
  "timing": "执行射击动作时",
  "notes": "带 1 寸距离前缀的毁灭 1：对目标 1 寸内可见的其他敌人也各造 1 伤，属多目标，单列不算。"
}
```

## 示例二：守方位置条款（杀戮区：哈米吉多顿，驻防碉堡）

```json
{
  "id": "killzone-armageddon:garrison-cover",
  "source": {"type": "killzone", "name_en": "Garrisoning a Bunker", "name_zh": "驻防碉堡",
             "anchor": "下载PDF_2026-12/_core/killzones_wahapedia_2026-12-25.txt:708"},
  "text_en": "Whenever an operative is shooting a friendly operative that's garrisoning a bunker, if you can retain any cover saves, you can retain one additional cover save, or you can retain one cover save as a critical success instead. This isn't cumulative with improved cover saves from Vantage terrain.",
  "side": "defender", "affects": "shooting",
  "applies": {"operative": null, "keywords_any": null, "weapon_kind": "any", "weapon_name_any": null, "weapon_rule_any": null},
  "when": [{"k": "flag", "name": "garrisoning_bunker", "prompt": "被射击的特工是否正在驻防碉堡？"}],
  "effect": {"cover_improve_choice": "crit_or_extra"},
  "tier": "T1", "cost": {"cp": 0, "ap": 0, "limit": "不限"},
  "timing": "被射击时",
  "notes": "与制高点的掩体豁免改善不叠加。"
}
```

## 示例三：带互斥变体的交火计谋（咒缚军团）

`variants` 的第一个条件全真的变体取代 `effect`：

```json
"variants": [
  {"when": [{"k": "flag", "name": "materialised"}],
   "effect": {"add_rules": ["relentless"]}, "note": "本次激活入场落位"}
],
"effect": {"add_rules": ["ceaseless"]}
```

## 自检（每个文件写完后跑）

- 是合法 JSON；`schema_version`、`team`（或 `scope`）、`entries` 齐全。
- `id` 全库唯一；每条的 `text_en` 能在出处里逐字找到（空白与弯直引号差异可忽略）。
- `affects: shooting` 的条目 `effect` 或某个变体的 `effect` 非空；键都在上面的词表里。
- `when` 里的 `k` 都在词表里；自定的 `flag` 名与 `custom` 都带 `prompt`。
- 中文备注不含禁用词。
