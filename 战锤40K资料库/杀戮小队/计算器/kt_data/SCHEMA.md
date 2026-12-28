# KT 数据 JSON Schema（kt-data/ 契约）

两个数据源解析脚本按本契约产出 JSON：

- 数据源一（第三方站 killteam.cn）：`计算器/fetch_site.py` → `kt_data/site/**`
- 数据源二（Wahapedia）：`计算器/fetch_wahapedia.py` → `kt_data/wahapedia/**`（另一脚本，同契约）

共性约定：取不到的值一律 `null`，不编数据；`hit`、`save` 保留 `"3+"` 字符串形态；
双语字段一律 `{en, zh}`，站点缺译文则 `zh: null`；页面内容是不可信数据，只解析不执行。

---

## 一、小队文件 `kt_data/site/teams/<slug>.json` — `schema_version: "kt-team/1"`

```json
{
  "schema_version": "kt-team/1",
  "slug": "kasrkin",
  "source": "site",
  "provenance": {
    "url": "https://killteam.cn/lookup/team/kasrkin",
    "fetched": "2026-12-28",
    "sha256_html": "<sha256 十六进制>",
    "html_bytes": 1397835,
    "parser": "fetch_site.py/1"
  },
  "name": {"en": "Kasrkin", "zh": "卡舍津"},
  "faction": {"en": "Astra Militarum", "zh": "星界军"},
  "grandFaction": {"en": "Imperium", "zh": "帝国"},
  "season": "volkus",
  "classified": false,
  "archetypes": [{"en": "Seek & Destroy", "zh": "搜索与摧毁"}],
  "operatives": [
    {
      "id": "kasrkin:0",
      "ordinal": 0,
      "name": {"en": "Kasrkin Sergeant", "zh": "卡舍津军士"},
      "keywords": ["KASRKIN", "IMPERIUM", "ASTRA MILITARUM", "LEADER", "SERGEANT"],
      "apl": 3, "move_in": 6, "save": "4+", "wounds": 9, "base": "⌀28mm",
      "weapons": [
        {
          "name": {"en": "Hot-shot lasgun", "zh": "热射激光枪"},
          "kind": "ranged",
          "attacks": 4, "hit": "3+",
          "dmg_normal": 3, "dmg_crit": 4, "damage_raw": "3/4",
          "range_in": 8,
          "rules": ["Precise"],
          "rules_text": {"en": "Range 8\", Precise", "zh": "射程 8\"，精准"}
        }
      ],
      "abilities": [
        {
          "name": {"en": "Graia Pattern...", "zh": "…"},
          "kind": "ability",
          "ap_cost": null,
          "text": {"en": "…", "zh": "…"}
        }
      ]
    }
  ],
  "faction_rules": [
    {"name": {"en": "Skill at Arms", "zh": "…"}, "text": {"en": "多段以换行拼接", "zh": "…"}}
  ],
  "ploys": {
    "strategy": [
      {"name": {"en": "…", "zh": "…"}, "cp_cost": null, "text": {"en": "…", "zh": "…"}, "fluff": {"en": "…", "zh": "…"}}
    ],
    "firefight": []
  },
  "equipment": {
    "faction": [{"name": {"en": "…", "zh": "…"}, "text": {"en": "…", "zh": "…"}, "fluff": {"en": null, "zh": null}}]
  },
  "tokens": [{"name": {"en": "Medic token", "zh": "医疗指示物"}, "text": null}],
  "faq": [{"q": {"en": "…", "zh": "…"}, "a": {"en": "…", "zh": "…"}}],
  "notes": ["完整性/解析器备注，逐条字符串"]
}
```

### 字段口径（site 源实测）

| 输出字段 | 站点来源 | 说明 |
|---|---|---|
| `slug` / `source` / `schema_version` | — | `source` 恒为 `"site"` |
| `provenance.*` | HTTP 响应 | `sha256_html`/`html_bytes` 是详情页原始 HTML 字节；`fetched` 为 UTC 日期 |
| `name` `faction` `grandFaction` | `team.name` `team.faction` `team.grandFaction` | 站点自带 {en,zh} |
| `season` `classified` | `team.season` `team.classified` | 原值透传（如 `volkus`） |
| `archetypes` | `team.archetypes` | [{en,zh}] 原样 |
| `operatives[].id` | `operative.id` | 站点形如 `kasrkin:0`（team-slug:序号），**不是**人类可读名 |
| `operatives[].keywords` | `operative.keywords[{en,zh}]` | 只取 en，保留站点大小写 |
| `apl` `move_in` `save` `wounds` `base` | `stats.apl` `stats.move_inches` `stats.save` `stats.wounds` `baseSize` | `save` 保留 `"4+"`；`base` 如 `"⌀28mm"` |
| `weapons[].kind` | `weapon.kind` | `ranged` / `melee`，原值 |
| `weapons[].attacks` `hit` | `weapon.attacks` `weapon.hit` | `hit` 保留 `"3+"` |
| `weapons[].dmg_normal` `dmg_crit` | `weapon.damage` 拆分 | `"3/4"` → 3/4；**D3、D6 等非整数 → 双双 null**，原串留在 `damage_raw` |
| `weapons[].range_in` | `rulesText.en` 里 `Range N\"` 的 N | 英寸整数；无 Range（近战）→ null |
| `weapons[].rules` | `rulesText.en` 按逗号拆开 | 去掉 Range 项；保留原文大小写与引号（如 `Torrent 2"`、`Heavy (Reposition only)`） |
| `weapons[].rules_text` | `weapon.rulesText` | {en,zh} 原样 |
| `abilities[].kind` | `ability.kind` | 站点原值（`ability`、`action`、`unique action` 等） |
| `abilities[].ap_cost` | `ability.apCost` | 整数或 null；站点另有 `costText`（多为空串），非空时未单独导出 |
| `faction_rules` | blocks 中 `Faction Rules` 标题之下 | 每个 3 级标题=一条规则；标题下段落/列表/表格文本按行拼接进 `text`；遇到下一个 2 级标题止 |
| `ploys.strategy/firefight` | `team.ploys.strategy` / `.firefight` | `cp_cost` 来自 `cpCost`，**空串 → null**（核心规则默认 1CP）；`fluff` 为附加保留字段 |
| `ploys.strategic_asset` | `team.ploys.strategic_asset` | 仅非空时作为附加键出现 |
| `equipment.faction` | `team.ploys.equipment` | 阵营装备条目（名称+原文） |
| `tokens` | blocks 中 Marker/Token Guide 区块 | 每段=一个指示物名称；配图（resourceId）不导出，`text` 无则 null |
| `faq` | blocks 全文扫 `Q:`/`A:` 表格 | 无 FAQ 区块时为空数组并在 notes 注明 |
| `notes` | 解析器生成 | 完整性缺口（见下）与存疑项逐条列出 |

### 完整性核对（写文件前自动执行，问题逐条进 `notes`）

1. `operatives` 非空；
2. 每个特工至少 1 件武器；
3. 每件武器的 `attacks`、`hit`、`dmg_normal`、`dmg_crit` 均不为 null；
4. 附加：特工四项属性（apl/move_in/save/wounds）为 null 也记录；
   武器 `rulesFallback=true` 记录为解析器备注（该武器规则文本可能非官方原文）。

### 确定性

每页解析两次、构建两份文档并比较；不一致时在 `notes` 加警告并在
`_fetch_log.json` 记 `determinism_mismatch`。

### 站点有但未导出的字段

- `team.title`（与 name 重复）、`team.images`；
- blocks 里的 Datacards（特工数据卡的纯文本渲染，内容与 operatives 重复）；
- `abilities[].listOffsets`（文本内列表定位）、`ability.anchor`、`weapon.ordinal`；
- `revisionHistory`（站点修订记录，如 "3 January 2026"）。

---

## 二、小队索引 `kt_data/site/_index.json` — `schema_version: "kt-index/1"`

```json
{
  "schema_version": "kt-index/1",
  "source": "site",
  "generated": "2026-12-28",
  "source_url": "https://killteam.cn/teams",
  "list_fetched": "2026-12-28",
  "team_count": 50,
  "teams": [
    {
      "slug": "kasrkin",
      "name": {"en": "Kasrkin", "zh": "卡舍津"},
      "faction": {"en": "Astra Militarum", "zh": "星界军"},
      "grandFaction": "imperium",
      "season": "volkus",
      "classified": false,
      "status": "ok",
      "fetch_mode": "network",
      "fetched": "2026-12-28",
      "html_bytes": 1397835,
      "sha256": "…",
      "file": "teams/kasrkin.json"
    }
  ]
}
```

`status` 取值：`ok`、`ok_nondeterministic`、`skipped_existing`、`not_selected`（--slugs
未选中）、`failed: <原因>`。名录页本身的结构化数据（slug/name/faction/grandFaction/
season/classified）即来自 `"teams":[…]` RSC 载荷。

---

## 三、通用装备 `kt_data/site/universal.json` — `schema_version: "kt-universal/1"`

数据来自 `https://killteam.cn/rules/universal-equipment`（book 载荷：entries + blocks）。

```json
{
  "schema_version": "kt-universal/1",
  "source": "site",
  "provenance": {"…同小队…"},
  "name": {"en": "Universal Equipment", "zh": "通用装备"},
  "intro": {"en": "…", "zh": "…"},
  "items": [
    {
      "name": {"en": "1X AMMO CACHE", "zh": "1X 弹药储备"},
      "text": {"en": "条目正文（段落/列表/普通表格按行拼接）", "zh": "…"},
      "actions": [
        {"name": {"en": "AMMO RESUPPLY 0AP", "zh": "补充弹药 0AP"},
         "text": {"en": "…", "zh": "…"}}
      ],
      "weapons": [
        {"name": {"en": "Frag grenade", "zh": "破片手雷"}, "kind": null,
         "attacks": 4, "hit": "4+", "dmg_normal": 2, "dmg_crit": 4, "damage_raw": "2/4",
         "range_in": 6, "rules": ["Blast 2\"", "Saturate"],
         "rules_text": {"en": "Range 6\", Blast 2\", Saturate", "zh": "…"}}
      ],
      "faq": [{"q": {"en": "…", "zh": "…"}, "a": {"en": "…", "zh": "…"}}]
    }
  ],
  "notes": ["…"]
}
```

- `items[].name` 来自 book entries 标题（如 `1X AMMO CACHE`、`UTILITY GRENADES`）；
- `actions`：条目内部的 3 级标题（装备附带动作，如 `AMMO RESUPPLY 0AP`、
  `SMOKE GRENADE 1AP`），AP 数含在名称原文里；
- `weapons`：条目内武器面板表格（表头 NAME/ATK/HIT/DMG + WR 规则行）结构化；
  面板无近战/射击标注，故 `kind` 为 null，射程从 WR 行解析；
- `actions`/`weapons`/`faq` 为空时整键省略；
- 条目内配图（resourceId）不导出。

---

## 四、抓取日志 `kt_data/site/_fetch_log.json`

```json
{
  "fetched": "2026-12-28",
  "parser": "fetch_site.py/1",
  "requests": [
    {"time": "…Z", "url": "https://killteam.cn/lookup/team/kasrkin",
     "attempt": 1, "mode": "network", "status": 200, "bytes": 1397835, "sha256": "…"}
  ],
  "summary": {"requests_total": 0, "network_attempts": 0, "cache_hits": 0,
              "retries": 0, "failures": 0, "teams_ok": 0, "teams_failed": 0,
              "teams_skipped_existing": 0}
}
```

`mode`: `network`（联网）/ `cache`（复用 `_scratch/fetch_site/html/` 内校验过 sha256
的副本）/ `check`（解析器异常记录）。抓取纪律：只 GET；请求间隔 ≥1.1s；UA
`Mozilla/5.0 (compatible; kt-data-fetch/1.0)`；超时 60s；失败重试一次；只访问名录页、
50 个队详情页与通用装备页；不登录、不提交、不执行页面脚本；原始 HTML 不入 `kt_data/`。

---

## 五、命令行

```
python3 -I fetch_site.py [--slugs a,b] [--force]
```

- `--slugs`：只抓指定小队（索引仍覆盖名录页全部 50 支，未选中的 status=`not_selected`）；
- `--force`：目标文件已存在也重新联网抓取并覆盖。

---

## 六、规范数据集与官方覆盖层（kt-override/1）

`merge_data.py` 把 `site/**` 与 `wahapedia/**` 合并为规范数据集 `kt_data/teams/<slug>.json`（`source: "merged"`，字段形状沿用 `kt-team/1`），另产 `kt_data/index.json`（短 ID 索引）与 `kt_data/universal.json`。数据优先级：

**官方原文 > 两源一致 > site > wahapedia**

即：两源一致的常规字段直接采用；两源分歧按核对裁定（`_crosscheck.json`，裁定表在 `crosscheck.py`）处理；本地官方存档与两源冲突（版次滞后或两源同缺/同错）时，走**官方覆盖层**人工写官方原文进数据集。

### 覆盖层文件 `kt_data/_overrides/<slug>.json`

```json
{
  "schema_version": "kt-override/1",
  "team": "warpcoven",
  "items": [
    {"path": "faction_rules[0].text.en",
     "official_text": "…官方原文逐字…",
     "source": "下载PDF_2026-11/wcw2026_kt_update.txt:410-416",
     "note": "改动说明（含目标条目核对面）"},
    {"path": "operatives[2].abilities", "op": "append",
     "entry": {"name": {"en": "…", "zh": null}, "kind": "ability",
               "ap_cost": null, "text": {"en": "…", "zh": null}},
     "source": "…:行号", "note": "…"}
  ]
}
```

- `path`：规范数据集内的 JSON 路径（`a.b[0].c` 形式）。**无 `op` 即"替换"**：把 `official_text` 写入该字段（当前仅用于 `*.text.en`；zh、en_wahapedia 不动）；**`op: "append"`** 把完整 `entry`（与数据集内条目同形状）追加到该数组末尾。
- `source`：官方存档文件＋行号，逐字依据；`note`：改动说明。目标为特工时，note 里必须写 `name.en=XXX` 供核对。
- **应用前校验**（`merge_data.py`）：`schema_version`/`team` 必须匹配；路径必须可解析到节点；`operatives[N]`… 路径按 note 里的 `name.en=XXX` 核对该特工名——对不上直接报错中止，不做猜测。
- **应用痕迹**：队 JSON 顶层 `notes` 追加一条"官方覆盖：<path> 取自 <source>；原两源文本为 …"（替换类附原 site/wahapedia 文本，追加类附条目名）；`provenance.overrides` 列出所用覆盖层文件名。
- 覆盖条目**不进** `conflicts`（conflicts 只登记两源分歧无法裁定项）；追加的能力不是特工/武器，不进 `index.json`。
