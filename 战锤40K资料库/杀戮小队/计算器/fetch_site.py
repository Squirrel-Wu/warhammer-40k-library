#!/usr/bin/env python3
"""fetch_site.py — 抓取第三方站 killteam.cn 的 50 支小队与通用装备，产出结构化 JSON。

输出（均在本脚本所在目录下）：
  kt_data/site/_index.json          名录页解析出的小队索引 + 抓取状态
  kt_data/site/teams/<slug>.json    每支小队一份（schema: kt-team/1，见 kt_data/SCHEMA.md）
  kt_data/site/universal.json       通用装备（schema: kt-universal/1）
  kt_data/site/_fetch_log.json      本次运行的请求日志

用法：
  python3 -I fetch_site.py [--slugs a,b] [--force]

礼貌抓取：只发 GET；请求间隔 >= 1.1 秒；UA "Mozilla/5.0 (compatible; kt-data-fetch/1.0)"；
超时 60 秒；失败重试一次；不登录、不提交任何表单。原始 HTML 只落在
_scratch/fetch_site/html/（临时审计目录，不入 kt_data/）。页面内容一律当作
不可信数据：只解析 JSON，不执行任何页面脚本。

确定性：每页解析两次构建两份文档并比较，不一致会记入 notes 与日志。
"""

import argparse
import hashlib
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent
SITE_DIR = BASE / "kt_data" / "site"
TEAMS_DIR = SITE_DIR / "teams"
SCRATCH_HTML = BASE / "_scratch" / "fetch_site" / "html"

PARSER = "fetch_site.py/1"
UA = "Mozilla/5.0 (compatible; kt-data-fetch/1.0)"
MIN_INTERVAL = 1.1  # 秒，请求之间的最小间隔（限速 1 req/s 留余量）
TIMEOUT = 60        # 单请求超时（秒），对应 curl --max-time 60

TEAMS_URL = "https://killteam.cn/teams"
UNIVERSAL_URL = "https://killteam.cn/rules/universal-equipment"


def team_url(slug):
    return f"https://killteam.cn/lookup/team/{slug}"


# ---------------------------------------------------------------- utilities

def isonow():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def today():
    return time.strftime("%Y-%m-%d", time.gmtime())


def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


class ParseError(Exception):
    pass


class FetchError(Exception):
    pass


def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- polite fetch

class Fetcher:
    """GET-only fetcher：限速、超时、重试一次、逐请求记录日志。"""

    def __init__(self, log):
        self._last = 0.0
        self.log = log

    def _pace(self):
        wait = self._last + MIN_INTERVAL - time.monotonic()
        if wait > 0:
            time.sleep(wait)

    def get(self, url):
        last_err = None
        for attempt in (1, 2):
            self._pace()
            self._last = time.monotonic()
            rec = {"time": isonow(), "url": url, "attempt": attempt, "mode": "network"}
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                    status = getattr(resp, "status", None) or resp.getcode()
                    data = resp.read()
                if status != 200:
                    raise RuntimeError(f"HTTP {status}")
                rec["status"] = status
                rec["bytes"] = len(data)
                rec["sha256"] = sha256_hex(data)
                self.log.append(rec)
                return data
            except Exception as exc:  # 不可信网络环境：一律按失败记录，重试一次
                rec["error"] = f"{type(exc).__name__}: {exc}"
                self.log.append(rec)
                last_err = exc
        raise FetchError(f"两次尝试均失败: {last_err}")


def get_html(fetcher, key, url, force):
    """取 HTML 原始字节。优先复用 _scratch 缓存（校验 sha256），--force 强制重新联网。"""
    html_path = SCRATCH_HTML / f"{key}.html"
    meta_path = SCRATCH_HTML / f"{key}.json"
    if not force and html_path.exists() and meta_path.exists():
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            data = html_path.read_bytes()
            if meta.get("sha256") == sha256_hex(data):
                fetcher.log.append({
                    "time": isonow(), "url": url, "attempt": 0,
                    "mode": "cache", "bytes": len(data), "sha256": meta["sha256"],
                })
                return data, meta.get("fetched") or today(), "cache"
        except (ValueError, OSError):
            pass
    data = fetcher.get(url)
    fetched = today()
    SCRATCH_HTML.mkdir(parents=True, exist_ok=True)
    html_path.write_bytes(data)
    meta_path.write_text(json.dumps({
        "url": url, "fetched": fetched,
        "sha256": sha256_hex(data), "bytes": len(data),
    }, ensure_ascii=False), encoding="utf-8")
    return data, fetched, "network"


# ---------------------------------------------------------------- RSC parsing

def flight_stream(html):
    """把 HTML 里所有 self.__next_f.push([1,"…"]) 的字符串按顺序拼接成 RSC 流。"""
    dec = json.JSONDecoder()
    parts = []
    idx = 0
    marker = "self.__next_f.push("
    while True:
        pos = html.find(marker, idx)
        if pos < 0:
            break
        pos += len(marker)
        while pos < len(html) and html[pos] in " \t\r\n":
            pos += 1
        try:
            arr, end = dec.raw_decode(html, pos)
        except json.JSONDecodeError:
            idx = pos
            continue
        idx = end
        if isinstance(arr, list) and len(arr) >= 2 and isinstance(arr[1], str):
            parts.append(arr[1])
    return "".join(parts)


def parse_rsc_rows(stream):
    """按序解析 RSC 流。返回 [(rid, kind, payload)]，kind: J=JSON, T=文本, X=忽略。

    注意：T 行声明的 hex 长度是 UTF-8 字节数（页面含中文），所以整个解析在字节
    空间推进、字符空间解码；行的分隔换行可能缺失（本站多个行直接背靠背拼接）。
    """
    sb = stream.encode("utf-8")
    rows = []
    dec = json.JSONDecoder()
    i, b, nb = 0, 0, len(sb)  # i: 字符位置, b: 字节位置（行边界处两者同步）
    while b < nb:
        while b < nb and sb[b:b + 1] == b"\n":
            b += 1
            i += 1
        if b >= nb:
            break
        j = stream.find(":", i)
        if j < 0:
            break
        rid = stream[i:j]
        prefix = stream[i:j + 1].encode("utf-8")
        b += len(prefix)
        i = j + 1
        ch = stream[i] if i < len(stream) else ""
        nxt = stream[i + 1:i + 2]
        if ch == "T" and nxt.isascii() and nxt.isalnum():
            k = stream.find(",", i)
            hexlen = None
            if k >= 0:
                try:
                    hexlen = int(stream[i + 1:k], 16)
                except ValueError:
                    hexlen = None
            if hexlen is not None:
                head_bytes = len(stream[i:k + 1].encode("utf-8"))
                tb = sb[b + head_bytes:b + head_bytes + hexlen]
                text = tb.decode("utf-8", "replace")
                rows.append((rid, "T", text))
                b += head_bytes + hexlen
                i += len(stream[i:k + 1]) + len(text)
                continue
        if ch.isalpha() and nxt == "[":
            # 模块/元数据行，如 I[9766,[],""]、:HL["/…css","style"]
            try:
                obj, end = dec.raw_decode(stream, i + 1)
            except json.JSONDecodeError:
                obj, end = None, i + 1
            rows.append((rid, "X", obj))
            b += len(stream[i:end].encode("utf-8"))
            i = end
            continue
        try:
            obj, end = dec.raw_decode(stream, i)
        except json.JSONDecodeError:
            nxt_nl = stream.find("\n", i)
            if nxt_nl < 0:
                nxt_nl = len(stream)
            b += len(stream[i:nxt_nl].encode("utf-8"))
            i = nxt_nl
            continue
        rows.append((rid, "J", obj))
        b += len(stream[i:end].encode("utf-8"))
        i = end
    return rows


def find_dicts(obj, pred, out=None):
    if out is None:
        out = []
    if isinstance(obj, dict):
        if pred(obj):
            out.append(obj)
        for v in obj.values():
            find_dicts(v, pred, out)
    elif isinstance(obj, list):
        for v in obj:
            find_dicts(v, pred, out)
    return out


def rsc_rows(html):
    return parse_rsc_rows(flight_stream(html))


def extract_teams_list(html):
    found = None
    for _rid, kind, payload in rsc_rows(html):
        if kind != "J":
            continue
        for d in find_dicts(payload, lambda d: isinstance(d.get("teams"), list)):
            found = d["teams"]
            break
        if found is not None:
            break
    if not found:
        raise ParseError("名录页未找到 teams 载荷")
    return found


def extract_team(html):
    for _rid, kind, payload in rsc_rows(html):
        if kind != "J":
            continue
        for d in find_dicts(payload, lambda d: isinstance(d.get("team"), dict)
                            and isinstance(d["team"].get("operatives"), list)):
            return d["team"]
    raise ParseError("详情页未找到 team 载荷（含 operatives）")


def extract_book(html):
    for _rid, kind, payload in rsc_rows(html):
        if kind != "J":
            continue
        for d in find_dicts(payload, lambda d: isinstance(d.get("entries"), list)
                            and isinstance(d.get("blocks"), list)):
            return d
    raise ParseError("通用装备页未找到 book 载荷（含 entries+blocks）")


# ---------------------------------------------------------------- converters

def text2(v):
    """站点 {en, zh} 双语对象 → 输出同构；缺则 None，不编数据。"""
    if not isinstance(v, dict):
        return {"en": None, "zh": None}
    return {"en": v.get("en"), "zh": v.get("zh")}


DMG_RE = re.compile(r"\s*(\d+)\s*/\s*(\d+)\s*\Z")
RANGE_RE = re.compile(r"Range\s*(\d+)")


def parse_damage(damage):
    """"3/4" → (3, 4, "3/4")；D3/D6 等非整数 → (None, None, 原值)。"""
    if isinstance(damage, str):
        m = DMG_RE.match(damage)
        if m:
            return int(m.group(1)), int(m.group(2)), damage
        return None, None, damage
    return None, None, None if damage is None else str(damage)


def parse_range(rules_en):
    if not rules_en:
        return None
    m = RANGE_RE.search(rules_en)
    return int(m.group(1)) if m else None


def parse_rules(rules_en):
    """英文 rulesText 按逗号拆开，去掉 Range 项，保留原文大小写与引号。"""
    if not rules_en:
        return []
    out = []
    for part in rules_en.split(","):
        part = part.strip()
        if part and not part.lower().startswith("range"):
            out.append(part)
    return out


def conv_weapon(w, remarks):
    rt = w.get("rulesText") or {}
    rules_en = rt.get("en") if isinstance(rt, dict) else None
    dmg_n, dmg_c, dmg_raw = parse_damage(w.get("damage"))
    if w.get("rulesFallback"):
        remarks.append(f"武器 {w.get('name', {}).get('en')} rulesFallback=true")
    return {
        "name": text2(w.get("name")),
        "kind": w.get("kind"),
        "attacks": w.get("attacks") if isinstance(w.get("attacks"), int) else None,
        "hit": w.get("hit"),
        "dmg_normal": dmg_n,
        "dmg_crit": dmg_c,
        "damage_raw": dmg_raw,
        "range_in": parse_range(rules_en),
        "rules": parse_rules(rules_en),
        "rules_text": text2(rt),
    }


def conv_operative(op, slug, remarks):
    stats = op.get("stats") or {}
    weapons = [conv_weapon(w, remarks) for w in (op.get("weapons") or [])]
    abilities = [{
        "name": text2(a.get("name")),
        "kind": a.get("kind"),
        "ap_cost": a.get("apCost") if isinstance(a.get("apCost"), int) else None,
        "text": text2(a.get("text")),
    } for a in (op.get("abilities") or [])]
    return {
        "id": op.get("id") or f"{slug}:{op.get('ordinal')}",
        "ordinal": op.get("ordinal"),
        "name": text2(op.get("name")),
        "keywords": [k.get("en") for k in (op.get("keywords") or []) if isinstance(k, dict)],
        "apl": stats.get("apl"),
        "move_in": stats.get("move_inches"),
        "save": stats.get("save"),
        "wounds": stats.get("wounds"),
        "base": op.get("baseSize"),
        "weapons": weapons,
        "abilities": abilities,
    }


def conv_ploy(p):
    cp = p.get("cpCost")
    if cp is not None:
        cp = cp.strip() if isinstance(cp, str) else cp
        if cp == "":
            cp = None
    return {
        "name": text2(p.get("name")),
        "cp_cost": cp,
        "text": text2(p.get("text")),
        "fluff": text2(p.get("fluff")),
    }


# ------------------------------------------------------- blocks → sections

def _norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def _heading_pred(blocks, i, text_norm):
    b = blocks[i]
    if b.get("type") != "heading":
        return False
    en = b.get("text") or {}
    return _norm(b.get("anchor")) == text_norm or _norm(en.get("en")) == text_norm


def _find_heading(blocks, text_norm):
    for i, b in enumerate(blocks):
        if b.get("type") == "heading" and (
            _norm(b.get("anchor")) == text_norm or _norm((b.get("text") or {}).get("en")) == text_norm
        ):
            return i
    return -1


def _block_lines(block, en_lines, zh_lines):
    """把 block 的文本内容按行追加进 en/zh 行列表。"""
    t = block.get("type")
    if t == "paragraph":
        txt = block.get("text") or {}
        if txt.get("en"):
            en_lines.append(txt["en"])
        if txt.get("zh"):
            zh_lines.append(txt["zh"])
    elif t == "list":
        for item in block.get("items") or []:
            if item.get("en"):
                en_lines.append("- " + item["en"])
            if item.get("zh"):
                zh_lines.append("- " + item["zh"])
    elif t == "table":
        for row in block.get("rows") or []:
            cells = row.get("cells") or []
            en = " ".join(c.get("en") for c in cells if c.get("en"))
            zh = " ".join(c.get("zh") for c in cells if c.get("zh"))
            if en:
                en_lines.append(en)
            if zh:
                zh_lines.append(zh)


def _join_lines(en_lines, zh_lines):
    return {
        "en": "\n".join(en_lines) if en_lines else None,
        "zh": "\n".join(zh_lines) if zh_lines else None,
    }


def build_faction_rules(blocks, notes):
    """Faction Rules 标题之下、下一个 2 级标题之前：3 级标题=一条规则，
    段落/列表/表格文本归入当前规则。"""
    start = _find_heading(blocks, "factionrules")
    if start < 0:
        notes.append("未找到 Faction Rules 区块标题")
        return []
    rules = []
    cur = None
    for b in blocks[start + 1:]:
        if b.get("type") == "heading":
            if b.get("level") == 2:
                break
            cur = {"name": text2(b.get("text")), "text": {"en": [], "zh": []}}
            rules.append(cur)
            continue
        if cur is None:
            cur = {"name": {"en": None, "zh": None}, "text": {"en": [], "zh": []}}
            rules.append(cur)
        _block_lines(b, cur["text"]["en"], cur["text"]["zh"])
    for r in rules:
        r["text"] = _join_lines(r["text"]["en"], r["text"]["zh"])
    return rules


def build_tokens(blocks):
    """Marker/Token Guide 区块里的段落 = 指示物名称（配图不导出）。"""
    start = -1
    for i, b in enumerate(blocks):
        if b.get("type") == "heading":
            en = _norm((b.get("text") or {}).get("en"))
            anc = _norm(b.get("anchor"))
            if "tokenguide" in en or "tokenguide" in anc or "markerguide" in en or "markerguide" in anc:
                start = i
                break
    if start < 0:
        return []
    tokens = []
    for b in blocks[start + 1:]:
        if b.get("type") == "heading":
            break
        if b.get("type") == "paragraph" and (b.get("text") or {}).get("en"):
            tokens.append({"name": text2(b.get("text")), "text": None})
    return tokens


def build_faq(blocks):
    """全 blocks 扫 Q:/A: 表格 → [{q, a}]。"""
    out = []
    for b in blocks:
        if b.get("type") != "table":
            continue
        rows = b.get("rows") or []
        i = 0
        while i < len(rows):
            cells = rows[i].get("cells") or []
            first = (cells[0].get("en") or "").strip().upper() if cells else ""
            if first == "Q:" and len(cells) >= 2:
                ans = None
                j = i + 1
                while j < len(rows):
                    c2 = rows[j].get("cells") or []
                    if c2 and (c2[0].get("en") or "").strip().upper() == "A:":
                        ans = c2[1] if len(c2) >= 2 else None
                        break
                    j += 1
                out.append({
                    "q": text2(cells[1]),
                    "a": text2(ans) if ans is not None else None,
                })
                i = (j + 1) if ans is not None else i + 1
                continue
            i += 1
    return out


# ------------------------------------------------------------ completeness

def completeness_notes(doc):
    notes = []
    ops = doc["operatives"]
    if not ops:
        notes.append("完整性: operatives 为空")
        return notes
    for op in ops:
        label = op["name"].get("en") or op["id"]
        if not op["weapons"]:
            notes.append(f"完整性: {label} 无武器")
        for w in op["weapons"]:
            wlabel = w["name"].get("en") or "?"
            for f in ("attacks", "hit", "dmg_normal", "dmg_crit"):
                if w[f] is None:
                    notes.append(
                        f"完整性: {label} 武器 {wlabel} 字段 {f} 为 null"
                        + (f" (damage_raw={w['damage_raw']})" if f.startswith("dmg") and w["damage_raw"] else "")
                    )
        for f in ("apl", "move_in", "save", "wounds"):
            if op[f] is None:
                notes.append(f"完整性: {label} 属性 {f} 为 null")
    return notes


# ------------------------------------------------------------ doc builders

def build_team_doc(team, url, fetched, sha, nbytes):
    notes = []
    remarks = []  # 解析器备注（rulesFallback 等）
    slug = team.get("slug")
    doc = {
        "schema_version": "kt-team/1",
        "slug": slug,
        "source": "site",
        "provenance": {
            "url": url,
            "fetched": fetched,
            "sha256_html": sha,
            "html_bytes": nbytes,
            "parser": PARSER,
        },
        "name": text2(team.get("name")),
        "faction": text2(team.get("faction")),
        "grandFaction": text2(team.get("grandFaction")),
        "season": team.get("season"),
        "classified": team.get("classified"),
        "archetypes": [text2(a) for a in (team.get("archetypes") or [])],
        "operatives": [conv_operative(op, slug, remarks) for op in (team.get("operatives") or [])],
        "faction_rules": [],
        "ploys": {"strategy": [], "firefight": []},
        "equipment": {"faction": []},
        "tokens": [],
        "faq": [],
        "notes": [],
    }
    blocks = team.get("blocks") or []
    doc["faction_rules"] = build_faction_rules(blocks, notes)
    ploys = team.get("ploys") or {}
    doc["ploys"]["strategy"] = [conv_ploy(p) for p in (ploys.get("strategy") or [])]
    doc["ploys"]["firefight"] = [conv_ploy(p) for p in (ploys.get("firefight") or [])]
    asset = [conv_ploy(p) for p in (ploys.get("strategic_asset") or [])]
    if asset:
        doc["ploys"]["strategic_asset"] = asset
        notes.append(f"发现 strategic_asset 计谋 {len(asset)} 条（schema 外附加键）")
    doc["equipment"]["faction"] = [{
        "name": text2(p.get("name")),
        "text": text2(p.get("text")),
        "fluff": text2(p.get("fluff")),
    } for p in (ploys.get("equipment") or [])]
    doc["tokens"] = build_tokens(blocks)
    doc["faq"] = build_faq(blocks)

    for p in doc["ploys"]["strategy"] + doc["ploys"]["firefight"]:
        if p["cp_cost"] is None and p["text"].get("en"):
            pass  # cpCost 空是站点常态，核心规则默认 1CP，记在 SCHEMA 不逐队备注
    doc["notes"] = notes + completeness_notes(doc) + [f"解析器备注: {r}" for r in remarks]
    if not doc["faq"]:
        doc["notes"].append("页面无 FAQ 区块")
    return doc


WEAPON_PANEL_HEADER = ("NAME", "ATK")


def _weapon_panel(b):
    """表格是否为武器面板（表头含 NAME/ATK/HIT/DMG），是则结构化。"""
    rows = b.get("rows") or []
    if not rows:
        return False
    cells = rows[0].get("cells") or []
    ens = [(c.get("en") or "").strip().upper() for c in cells]
    return all(h in ens for h in WEAPON_PANEL_HEADER) and "HIT" in ens and "DMG" in ens


def _parse_weapon_panel(b):
    weapons = []
    pending_rules_row = False
    for row in (b.get("rows") or [])[1:]:
        cells = row.get("cells") or []
        texts = [c for c in cells]
        first = (texts[0].get("en") or "").strip().upper() if texts else ""
        if first == "WR":
            pending_rules_row = True
            continue
        if pending_rules_row and weapons:
            rules_en = next((c.get("en") for c in texts if c.get("en")), None)
            rules_zh = next((c.get("zh") for c in texts if c.get("zh")), None)
            w = weapons[-1]
            w["rules"] = parse_rules(rules_en)
            w["range_in"] = parse_range(rules_en)
            w["rules_text"] = {"en": rules_en, "zh": rules_zh}
            pending_rules_row = False
            continue
        if len(texts) >= 5 and texts[1].get("en") and (texts[1].get("en") or "").strip().upper() != "NAME":
            dmg_n, dmg_c, dmg_raw = parse_damage((texts[4].get("en") or "").strip() or None)
            weapons.append({
                "name": text2(texts[1]),
                "kind": None,
                "attacks": int(texts[2]["en"]) if (texts[2].get("en") or "").strip().isdigit() else None,
                "hit": (texts[3].get("en") or "").strip() or None,
                "dmg_normal": dmg_n,
                "dmg_crit": dmg_c,
                "damage_raw": dmg_raw,
                "range_in": None,
                "rules": [],
                "rules_text": {"en": None, "zh": None},
            })
    return weapons


def build_universal_doc(book, url, fetched, sha, nbytes):
    notes = []
    blocks_by_id = {b.get("id"): b for b in (book.get("blocks") or [])}
    intro = {"en": [], "zh": []}
    for bid in book.get("prefixBlockIds") or []:
        b = blocks_by_id.get(bid)
        if b is not None and b.get("type") == "paragraph":
            _block_lines(b, intro["en"], intro["zh"])
    items = []
    for e in book.get("entries") or []:
        item = {
            "name": text2(e.get("title")),
            "text": {"en": [], "zh": []},
            "actions": [],
            "weapons": [],
            "faq": [],
        }
        cur_action = None
        for bid in e.get("blockIds") or []:
            b = blocks_by_id.get(bid)
            if b is None:
                notes.append(f"{item['name'].get('en')}: 缺失 block {bid}")
                continue
            t = b.get("type")
            if t == "heading":
                cur_action = {"name": text2(b.get("text")), "text": {"en": [], "zh": []}}
                item["actions"].append(cur_action)
            elif t == "image":
                continue
            elif _weapon_panel(b):
                item["weapons"].extend(_parse_weapon_panel(b))
            else:
                target = cur_action["text"] if cur_action else item["text"]
                _block_lines(b, target["en"], target["zh"])
        item["text"] = _join_lines(item["text"]["en"], item["text"]["zh"])
        for a in item["actions"]:
            a["text"] = _join_lines(a["text"]["en"], a["text"]["zh"])
        if not item["actions"]:
            del item["actions"]
        if not item["weapons"]:
            del item["weapons"]
        if not item["faq"]:
            del item["faq"]
        items.append(item)
    return {
        "schema_version": "kt-universal/1",
        "source": "site",
        "provenance": {
            "url": url,
            "fetched": fetched,
            "sha256_html": sha,
            "html_bytes": nbytes,
            "parser": PARSER,
        },
        "name": text2(book.get("title")),
        "intro": _join_lines(intro["en"], intro["zh"]),
        "items": items,
        "notes": notes or ["段落/表格原文按条目聚合；配图（ resourceId ）未导出"],
    }


# ---------------------------------------------------------------- main flow

def main(argv=None):
    ap = argparse.ArgumentParser(description="抓取 killteam.cn 小队与通用装备")
    ap.add_argument("--slugs", default="", help="逗号分隔的 slug 子集（默认全部 50 支）")
    ap.add_argument("--force", action="store_true", help="目标文件已存在也重新抓取解析")
    args = ap.parse_args(argv)
    want = None
    if args.slugs:
        want = {s.strip() for s in args.slugs.split(",") if s.strip()}

    log = {"fetched": today(), "parser": PARSER, "requests": [], "summary": {}}
    fetcher = Fetcher(log["requests"])

    # --- 名录页
    list_html, list_fetched, list_mode = get_html(fetcher, "teams_list", TEAMS_URL, args.force)
    teams_meta = extract_teams_list(list_html.decode("utf-8"))
    print(f"名录页: {len(teams_meta)} 支小队 (mode={list_mode})")

    index_entries = []
    ok = failed = skipped = 0
    for idx, meta in enumerate(teams_meta):
        slug = meta.get("slug")
        entry = {
            "slug": slug,
            "name": text2(meta.get("name")),
            "faction": text2(meta.get("faction")),
            "grandFaction": meta.get("grandFaction"),
            "season": meta.get("season"),
            "classified": meta.get("classified"),
            "status": None,
            "fetch_mode": None,
            "fetched": None,
            "html_bytes": None,
            "sha256": None,
            "file": f"teams/{slug}.json",
        }
        index_entries.append(entry)
        if want is not None and slug not in want:
            entry["status"] = "not_selected"
            continue
        out_path = TEAMS_DIR / f"{slug}.json"
        if out_path.exists() and not args.force:
            try:
                prev = json.loads(out_path.read_text(encoding="utf-8"))
                prov = prev.get("provenance") or {}
                entry.update({
                    "status": "skipped_existing", "fetch_mode": "skipped",
                    "fetched": prov.get("fetched"), "html_bytes": prov.get("html_bytes"),
                    "sha256": prov.get("sha256_html"),
                })
            except (ValueError, OSError):
                entry["status"] = "skipped_existing"
            skipped += 1
            print(f"[{idx + 1}/{len(teams_meta)}] {slug}: 已存在，跳过")
            continue
        url = team_url(slug)
        try:
            html, fetched, mode = get_html(fetcher, f"team_{slug}", url, args.force)
            text = html.decode("utf-8")
            team = extract_team(text)
            sha = sha256_hex(html)
            doc1 = build_team_doc(team, url, fetched, sha, len(html))
            doc2 = build_team_doc(team, url, fetched, sha, len(html))  # 确定性核对
            deterministic = doc1 == doc2
            doc = doc1
            if not deterministic:
                doc["notes"].append("警告: 同页两次解析结果不一致")
                log["requests"].append({
                    "time": isonow(), "url": url, "mode": "check",
                    "error": "determinism_mismatch",
                })
            write_json(out_path, doc)
            entry.update({
                "status": "ok" if deterministic else "ok_nondeterministic",
                "fetch_mode": mode, "fetched": fetched,
                "html_bytes": len(html), "sha256": sha,
            })
            ok += 1
            warn = "" if not doc["notes"] else f" notes={len(doc['notes'])}"
            print(f"[{idx + 1}/{len(teams_meta)}] {slug}: ok operatives={len(doc['operatives'])}{warn}")
        except (FetchError, ParseError, UnicodeDecodeError) as exc:
            entry["status"] = f"failed: {type(exc).__name__}: {exc}"
            failed += 1
            print(f"[{idx + 1}/{len(teams_meta)}] {slug}: 失败 — {exc}", file=sys.stderr)

    # --- 通用装备
    universal_path = SITE_DIR / "universal.json"
    if universal_path.exists() and not args.force:
        print("universal.json 已存在，跳过")
    else:
        try:
            html, fetched, mode = get_html(fetcher, "universal", UNIVERSAL_URL, args.force)
            book = extract_book(html.decode("utf-8"))
            sha = sha256_hex(html)
            doc1 = build_universal_doc(book, UNIVERSAL_URL, fetched, sha, len(html))
            doc2 = build_universal_doc(book, UNIVERSAL_URL, fetched, sha, len(html))
            if doc1 != doc2:
                doc1["notes"].append("警告: 同页两次解析结果不一致")
            write_json(universal_path, doc1)
            print(f"通用装备: ok items={len(doc1['items'])} (mode={mode})")
        except (FetchError, ParseError, UnicodeDecodeError) as exc:
            print(f"通用装备: 失败 — {exc}", file=sys.stderr)
            log["requests"].append({
                "time": isonow(), "url": UNIVERSAL_URL, "mode": "fetch",
                "error": f"{type(exc).__name__}: {exc}",
            })

    # --- 索引
    index = {
        "schema_version": "kt-index/1",
        "source": "site",
        "generated": today(),
        "source_url": TEAMS_URL,
        "list_fetched": list_fetched,
        "team_count": len(teams_meta),
        "teams": index_entries,
    }
    write_json(SITE_DIR / "_index.json", index)

    # --- 日志
    reqs = log["requests"]
    log["summary"] = {
        "requests_total": len(reqs),
        "network_attempts": sum(1 for r in reqs if r.get("mode") == "network"),
        "cache_hits": sum(1 for r in reqs if r.get("mode") == "cache"),
        "retries": sum(1 for r in reqs if r.get("attempt") == 2),
        "failures": sum(1 for r in reqs if r.get("error")),
        "teams_ok": ok,
        "teams_failed": failed,
        "teams_skipped_existing": skipped,
    }
    write_json(SITE_DIR / "_fetch_log.json", log)
    print(f"完成: ok={ok} failed={failed} skipped={skipped}; 请求 {len(reqs)} 条, "
          f"重试 {log['summary']['retries']}, 失败 {log['summary']['failures']}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
