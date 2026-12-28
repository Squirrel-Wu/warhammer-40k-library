#!/usr/bin/env python3
"""fetch_wahapedia.py — 抓取 Wahapedia Kill Team 3rd edition 队页并转成结构化 JSON。

数据源二（wahapedia）。输出格式与 fetch_site.py（killteam.cn 数据源）保持一致：
kt_data/wahapedia/teams/<slug>.json、kt_data/wahapedia/_index.json、_fetch_log.json。

用法:
    python3 -I fetch_wahapedia.py [--slugs a,b] [--force]
    python3 -I fetch_wahapedia.py --offline-sample PATH [--slug SLUG]  # 离线解析调试

安全约定：页面内容不可信，只做正则/文本解析，绝不执行其中任何内容。
限速：每秒最多 1 个请求；失败重试一次后记录。
"""

import argparse
import hashlib
import html as html_mod
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

BASE_URL = "https://wahapedia.ru"
NAV_URL = BASE_URL + "/kill-team3/nav.html"
PARSER_ID = "fetch_wahapedia.py/1"
SCHEMA_VERSION = "kt-team/1"
REQUEST_INTERVAL_S = 1.0
REQUEST_TIMEOUT_S = 60

SCRIPT_DIR = Path(__file__).resolve().parent
OUT_DIR = SCRIPT_DIR / "kt_data" / "wahapedia"
TEAMS_DIR = OUT_DIR / "teams"

_last_request_start = [0.0]


# ---------------------------------------------------------------- utilities

def rate_limit():
    """保证任意两个请求开始时间间隔 >= REQUEST_INTERVAL_S。"""
    now = time.monotonic()
    delta = now - _last_request_start[0]
    if _last_request_start[0] > 0 and delta < REQUEST_INTERVAL_S:
        time.sleep(REQUEST_INTERVAL_S - delta)
    _last_request_start[0] = time.monotonic()


def http_get(url, log_entries):
    """GET 一个 URL，失败重试一次。返回 bytes 或 None。每次尝试都记录进日志。"""
    last_err = None
    for attempt in (1, 2):
        rate_limit()
        started = time.monotonic()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT_S) as resp:
                data = resp.read()
                status_code = getattr(resp, "status", None) or resp.getcode()
            entry = {
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
                "url": url,
                "attempt": attempt,
                "status": "ok",
                "http_status": status_code,
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
                "elapsed_ms": int((time.monotonic() - started) * 1000),
            }
            log_entries.append(entry)
            return data
        except Exception as exc:  # noqa: BLE001 — 需要记录任何网络层失败
            code = getattr(exc, "code", None)
            last_err = f"{type(exc).__name__}: {exc}" + (f" (HTTP {code})" if code else "")
            log_entries.append({
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
                "url": url,
                "attempt": attempt,
                "status": "error",
                "http_status": code,
                "bytes": None,
                "sha256": None,
                "elapsed_ms": int((time.monotonic() - started) * 1000),
                "error": last_err,
            })
            if attempt == 1:
                time.sleep(REQUEST_INTERVAL_S)
    print(f"  !! GET 失败(重试后): {url} -> {last_err}", file=sys.stderr)
    return None


_SCRIPT_RE = re.compile(r"<(script|style)\b.*?</\1>", re.S | re.I)
_COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
_SHOWFLUFF_RE = re.compile(r'<p class="ShowFluff[^"]*">.*?</p>', re.S)
_TAG_RE = re.compile(r"<[^>]+>")
_BLOCK_CLOSE_RE = re.compile(r"</(p|div|li|ul|ol|table|tr|td|h[1-6]|br)\b[^>]*>", re.I)
_BR_RE = re.compile(r"<br\s*/?>", re.I)
_WS_RE = re.compile(r"\s+")


def text_of(fragment, drop_fluff=False, multiline=False):
    """把 HTML 片段转成纯文本。只删除标签，不执行任何内容。

    multiline=True 时块级边界转为换行（对齐契约里 faction_rules “多段以换行拼接”）。
    """
    s = _SCRIPT_RE.sub(" ", fragment)
    s = _COMMENT_RE.sub(" ", s)
    if drop_fluff:
        s = _SHOWFLUFF_RE.sub(" ", s)
    sep = "\n" if multiline else " "
    s = _BR_RE.sub(sep, s)
    s = _BLOCK_CLOSE_RE.sub(sep, s)
    s = _TAG_RE.sub("", s)
    s = html_mod.unescape(s)
    s = s.replace("\ufeff", "")
    s = s.replace("\xa0", " ")
    if multiline:
        lines = [_WS_RE.sub(" ", ln).strip() for ln in s.split("\n")]
        return "\n".join(ln for ln in lines if ln)
    return _WS_RE.sub(" ", s).strip()


def strip_fluff(fragment):
    return _SHOWFLUFF_RE.sub(" ", fragment)


_DIV_TOKEN_RE = re.compile(r"<(/?)div\b[^>]*>", re.I)
_SPAN_TOKEN_RE = re.compile(r"<(/?)span\b[^>]*>", re.I)


def _balanced_blocks(fragment, token_re, pred):
    """返回所有满足 pred(open_tag) 的平衡块 (start, end)。"""
    blocks = []
    stack = []
    for m in token_re.finditer(fragment):
        if m.group(1) == "":  # opening
            stack.append((m.start(), m.group(0)))
        else:
            if stack:
                start, open_tag = stack.pop()
                if pred(open_tag):
                    blocks.append((start, m.end()))
    return blocks


def div_blocks(fragment, class_substr):
    word_re = re.compile(r'class="[^"]*\b%s\b[^"]*"' % re.escape(class_substr))
    return _balanced_blocks(fragment, _DIV_TOKEN_RE, lambda tag: bool(word_re.search(tag)))


_ITEM_STYLE_RE = re.compile(r'style="[^"]*padding:\s*2px 6px 10px 6px', re.I)


def item_blocks(fragment):
    """数据卡能力/脚注条目：按 padding 样式匹配的顶层 div 块（class 可为空）。"""
    return maximal_blocks(
        _balanced_blocks(fragment, _DIV_TOKEN_RE, lambda tag: bool(_ITEM_STYLE_RE.search(tag))))


def span_block_at(fragment, open_start):
    """给定 '<span' 的位置，返回匹配的 '</span>' 结束位置。"""
    stack = 0
    for m in _SPAN_TOKEN_RE.finditer(fragment, open_start):
        if m.group(1) == "":
            stack += 1
        else:
            stack -= 1
            if stack == 0:
                return m.end()
    return len(fragment)


def maximal_blocks(blocks):
    """只保留不被其他块完全包含的块（外层）。"""
    kept = []
    for s, e in sorted(blocks, key=lambda b: (b[0], -(b[1] - b[0]))):
        contained = any(s >= s2 and e <= e2 and (s, e) != (s2, e2) for s2, e2 in kept)
        if not contained:
            kept.append((s, e))
    return kept


def section_between(content, heading_id, next_h2=True):
    """截取 <h2 id="heading_id"> 之后到下一个 <h2 的区段。找不到返回 None。"""
    m = re.search(r'<h2 id="%s"' % re.escape(heading_id), content)
    if not m:
        return None
    start = m.end()
    m2 = re.search(r"<h2\b", content[start:])
    end = start + m2.start() if m2 else len(content)
    return content[start:end]


def int_or_none(text):
    t = (text or "").strip()
    return int(t) if re.fullmatch(r"\d+", t) else None


# ---------------------------------------------------------------- slug 导航

def discover_teams(log_entries):
    """从 /kill-team3/nav.html 的 Kill Teams 下拉里取全部 slug、英文名、阵营分组。"""
    raw = http_get(NAV_URL, log_entries)
    if raw is None:
        return None
    nav_html = raw.decode("utf-8", errors="replace")
    teams = {}
    order = []
    faction_header = None
    faction_group = None
    pattern = re.compile(
        r'FactionHeader">([^<]*)</div>'                       # 一级阵营(Imperium/Chaos/…)
        r'|factionGroup_KT">([^<]*)</div>'                    # 二级阵营(Space Marines/…)
        r'|<a([^>]*)href="/kill-team3/kill-teams/([a-z0-9-]+)"([^>]*)>(.*?)</a>',
        re.S,
    )
    for m in pattern.finditer(nav_html):
        if m.group(1) is not None:
            faction_header = text_of(m.group(1))
        elif m.group(2) is not None:
            faction_group = text_of(m.group(2))
        else:
            slug = m.group(4)
            attrs = m.group(3) + m.group(5)
            display = re.sub(r"\s*N-CF\s*$", "", text_of(m.group(6))).strip()
            if slug in teams:
                continue
            cls_m = re.search(r'data-kt-classified="([01])"', attrs)
            classified = {"1": True, "0": False}.get(cls_m.group(1)) if cls_m else None
            teams[slug] = {
                "slug": slug,
                "name_en_nav": display,
                "faction_en": faction_group or faction_header,
                "grand_faction_en": faction_header,
                "classified": classified,
                "faction_header": faction_header,
                "url": f"{BASE_URL}/kill-team3/kill-teams/{slug}/",
            }
            order.append(slug)
    return [teams[s] for s in order]


# ---------------------------------------------------------------- 队页解析

_OP_ANCHOR_RE = re.compile(r'<a id="([A-Za-z0-9-]+)" name="[A-Za-z0-9-]+"></a>\s*<div class="pagebreak"')
_STAT_RES = {
    "apl": re.compile(r'pCell[^>]*>\s*APL\s*<div class="dsStat"><img[^>]*>(.*?)</div>', re.S),
    "move": re.compile(r'pCell[^>]*>\s*MOVE\s*<div class="dsStat"><img[^>]*>(.*?)</div>', re.S),
    "save": re.compile(r'pCell[^>]*>\s*SAVE\s*<div class="dsStat"><img[^>]*>(.*?)</div>', re.S),
    "wounds": re.compile(r'pCell[^>]*>\s*WOUNDS\s*<div class="dsStat"><img[^>]*>(.*?)</div>', re.S),
}
_TBODY_BKG_RE = re.compile(r'<tbody class="[^"]*\bbkg\b[^"]*">', re.I)


def parse_weapons_table(card_html, op_name, notes):
    """解析数据卡里的全部 <table class="wTable"> 武器表。"""
    weapons = []
    for tm in re.finditer(r'<table class="wTable"', card_html):
        # 表格不嵌套：截到配平的 </table>
        depth = 0
        end = len(card_html)
        for m in re.finditer(r"<(/?)table\b[^>]*>", card_html[tm.start():]):
            if m.group(1) == "":
                depth += 1
            else:
                depth -= 1
                if depth == 0:
                    end = tm.start() + m.end()
                    break
        table_html = card_html[tm.start():end]

        starts = [m.start() for m in _TBODY_BKG_RE.finditer(table_html)]
        for i, s in enumerate(starts):
            e = starts[i + 1] if i + 1 < len(starts) else len(table_html)
            block = table_html[s:e]

            kind_m = re.search(r"wsData(Ranged|Melee)\b", block)
            kind = {"Ranged": "ranged", "Melee": "melee"}.get(kind_m.group(1)) if kind_m else None
            if kind is None:
                notes.append(f"{op_name}: 武器行缺少 ranged/melee 标记 -> kind=null")

            name = None
            atk = hit = dmg = None
            wr_text = None
            for tr_m in re.finditer(r"<tr\b[^>]*>(.*?)</tr>", block, re.S):
                tr = tr_m.group(1)
                if 'colspan="6"' in tr and name is None:
                    cell = re.search(r'<td colspan="6"[^>]*>(.*?)</td>', tr, re.S)
                    if cell:
                        name = text_of(cell.group(1))
                cells = re.findall(r'<div class="ct pad2626">(.*?)</div>', tr, re.S)
                if len(cells) >= 3 and atk is None:
                    atk, hit, dmg = (text_of(c) for c in cells[:3])
                wr_m = re.search(r'class="wTable1_long pad2626">(.*?)</td>', tr, re.S)
                if not wr_m:
                    wr_m = re.search(r'class="wTable1_short pad2626">(.*?)</td>', tr, re.S)
                if wr_m and wr_text is None:
                    # 上标编号脚注统一按 '*' 保留（与星号脚注口径一致）
                    wr_text = text_of(re.sub(r"<sup[^>]*>.*?</sup>", "*",
                                             wr_m.group(1), flags=re.S))

            if not name:
                continue  # 不是武器行（防御性）

            attacks = int_or_none(atk or "")
            if attacks is None and atk:
                notes.append(f"{op_name} / {name}: ATK 非整数（原文 '{atk}'）-> attacks=null")
            elif attacks is None:
                notes.append(f"{op_name} / {name}: 未取到 ATK -> attacks=null")

            hit_val = hit or None
            if hit_val is None:
                notes.append(f"{op_name} / {name}: 未取到 HIT -> hit=null")

            damage_raw = dmg or None
            dmg_normal = dmg_crit = None
            if damage_raw:
                parts = damage_raw.split("/")
                dmg_normal = int_or_none(parts[0])
                dmg_crit = int_or_none(parts[1]) if len(parts) >= 2 else None
                # 契约口径：任一段非整数 -> 双双 null，原串保留在 damage_raw
                if dmg_normal is None or dmg_crit is None:
                    dmg_normal = dmg_crit = None
                if dmg_normal is None:
                    notes.append(f"{op_name} / {name}: DMG 含非整数或无暴伤段（原文 '{damage_raw}'）"
                                 "-> dmg_normal/dmg_crit=null")
            else:
                notes.append(f"{op_name} / {name}: 未取到 DMG -> dmg_normal/dmg_crit=null")

            chunks = []
            range_in = None
            if wr_text:
                for chunk in (c.strip() for c in wr_text.split(",")):
                    if not chunk or chunk == "-":
                        continue
                    chunks.append(chunk)
                    rm = re.match(r'^Range\s+(\d+)"$', chunk)
                    if rm:
                        range_in = int(rm.group(1))
                    elif re.match(r"^Range\s", chunk):
                        notes.append(f"{op_name} / {name}: Range 段无法取数值（'{chunk}'）-> range_in=null")
            # 契约口径：rules 去掉 Range 项；rules_text 保留原文全串（含 Range）
            rules = [c for c in chunks if not c.startswith("Range ")]

            weapons.append({
                "name": {"en": name, "zh": None},
                "kind": kind,
                "attacks": attacks,
                "hit": hit_val,
                "dmg_normal": dmg_normal,
                "dmg_crit": dmg_crit,
                "damage_raw": damage_raw,
                "range_in": range_in,
                "rules": rules,
                "rules_text": {"en": ", ".join(chunks) if chunks else None, "zh": None},
            })
    return weapons


def parse_abilities(card_html, op_name, notes):
    """解析数据卡能力（redfont / h_actions_ds / 粗体名）与脚注（星号或上标编号）。"""
    abilities = []
    footnotes = []
    for s, e in item_blocks(card_html):
        item = card_html[s:e]
        red = re.search(r'<span class="redfont">', item)
        act = re.search(r'<h3[^>]*class="h_actions_ds"[^>]*>(.*?)</h3>', item, re.S)
        is_footnote = (red is None and act is None
                       and (re.match(r'\s*<div\b[^>]*>\s*(<a\b[^>]*>\s*</a>\s*)*'
                                     r'(<span class="ast">|<sup\b)', item) is not None))
        if red:
            inner_end = span_block_at(item, red.start())
            name = text_of(item[red.end():inner_end]).rstrip(":").strip()
            body = text_of(item[inner_end:], drop_fluff=True).lstrip(":").strip()
            if not name:
                notes.append(f"{op_name}: 发现无名能力块 -> name=null")
            abilities.append({
                "name": {"en": name or None, "zh": None},
                "kind": "ability",
                "ap_cost": None,
                "text": {"en": body or None, "zh": None},
            })
        elif act:
            h3_inner = act.group(1)
            ap_m = re.search(r"<span>\s*(\d+)\s*AP\s*</span>", h3_inner, re.I)
            ap_cost = int(ap_m.group(1)) if ap_m else None
            if ap_m is None:
                raw_m = re.search(r"<span>\s*([^<>]*AP[^<>]*)\s*</span>", h3_inner, re.I)
                if raw_m:
                    notes.append(f"{op_name} / {text_of(re.sub(r'<span>[^<>]*AP</span>', ' ', h3_inner, flags=re.I))}: "
                                 f"AP 标记非单值（原文 '{raw_m.group(1)}'）-> ap_cost=null")
                else:
                    notes.append(f"{op_name}: 能力无 AP 标记 -> ap_cost=null")
            name = text_of(re.sub(r"<span>[^<>]*AP\s*</span>", " ", h3_inner, flags=re.I))
            body_html = item[act.end():]
            body = text_of(body_html, drop_fluff=True)
            abilities.append({
                "name": {"en": name or None, "zh": None},
                "kind": "unique_action",
                "ap_cost": ap_cost,
                "text": {"en": body or None, "zh": None},
            })
        elif is_footnote:
            txt = text_of(re.sub(r"<sup[^>]*>.*?</sup>", "*", item, flags=re.S), drop_fluff=True)
            if txt.startswith("*"):
                footnotes.append(txt)
            else:
                notes.append(f"{op_name}: 未识别的脚注块: {txt[:80]}")
        else:
            bold = re.match(r'\s*(?:<a[^>]*></a>\s*|<div[^>]*>\s*)*<b>([^<]+)</b>', item)
            if bold and bold.group(1).rstrip().endswith(":"):
                name = text_of(bold.group(1)).rstrip(":").strip()
                body = text_of(item[bold.end():], drop_fluff=True)
                abilities.append({
                    "name": {"en": name or None, "zh": None},
                    "kind": "ability",
                    "ap_cost": None,
                    "text": {"en": body or None, "zh": None},
                })
            else:
                txt = text_of(item, drop_fluff=True)
                notes.append(f"{op_name}: 未识别的数据卡文本块(未入 abilities): {txt[:80]}")
    return abilities, footnotes


def parse_keywords(card_html):
    m = re.search(r'<span class="dsKeywordData">', card_html)
    if not m:
        return None
    end = span_block_at(card_html, m.start())
    text = text_of(card_html[m.end():end])
    return [k.strip() for k in text.split(",") if k.strip()]


def parse_operatives(content, slug, notes):
    dm = re.search(r'<h2 id="Datacards"', content)
    if not dm:
        notes.append("未找到 Datacards 区 -> operatives 为空")
        return []
    start = dm.end()
    m2 = re.search(r"<h2\b", content[start:])
    region = content[start:start + m2.start()] if m2 else content[start:]

    anchors = list(_OP_ANCHOR_RE.finditer(region))
    if not anchors:
        notes.append("Datacards 区未找到特工锚点 -> operatives 为空")
        return []

    operatives = []
    for idx, am in enumerate(anchors):
        anchor_id = am.group(1)
        seg_start = am.end()
        seg_end = anchors[idx + 1].start() if idx + 1 < len(anchors) else len(region)
        card = region[seg_start:seg_end]

        nm = re.search(r'<h3 class="pTable_h3"><div>(.*?)(?:<a target="_blank"|</div>)', card, re.S)
        op_name = text_of(nm.group(1)) if nm else None
        op_label = op_name or anchor_id

        stats = {}
        for key, rx in _STAT_RES.items():
            sm = rx.search(card)
            stats[key] = text_of(sm.group(1)) if sm else None

        apl = int_or_none(stats.get("apl") or "")
        if apl is None:
            notes.append(f"{op_label}: APL 未取到或非整数 -> apl=null")
        move_in = int_or_none((stats.get("move") or "").replace('"', ""))
        if move_in is None:
            notes.append(f"{op_label}: MOVE 未取到或非整数（原文 '{stats.get('move')}'）-> move_in=null")
        save = stats.get("save") or None
        if save is None:
            notes.append(f"{op_label}: SAVE 未取到 -> save=null")
        wounds = int_or_none(stats.get("wounds") or "")
        if wounds is None:
            notes.append(f"{op_label}: WOUNDS 未取到或非整数 -> wounds=null")

        base = None
        bm = re.search(r'class="ShowBaseSize"[^>]*>(.*?)</td>', card, re.S)
        if bm:
            base = text_of(bm.group(1)) or None
        if not base:
            notes.append(f"{op_label}: 底座尺寸未取到 -> base=null")

        weapons = parse_weapons_table(card, op_label, notes)
        if not weapons:
            notes.append(f"{op_label}: 数据卡上未发现武器表 -> weapons 为空")
        abilities, footnotes = parse_abilities(card, op_label, notes)
        for fn in footnotes:
            notes.append(f"{op_label} 武器规则脚注: {fn}")

        keywords = parse_keywords(card)
        if not keywords:
            notes.append(f"{op_label}: 关键词未取到 -> keywords 为空")

        operatives.append({
            "id": f"{slug}:{anchor_id.lower()}",
            "ordinal": idx,
            "name": {"en": op_name, "zh": None},
            "keywords": keywords or [],
            "apl": apl,
            "move_in": move_in,
            "save": save,
            "wounds": wounds,
            "base": base,
            "weapons": weapons,
            "abilities": abilities,
        })
    return operatives


def parse_name_value_blocks(section_html, name_class):
    """stratWrapper 类块（计谋/装备）：返回 (name, body, fluff) 列表。"""
    out = []
    for s, e in maximal_blocks(div_blocks(section_html, "stratWrapper")):
        wrapper = section_html[s:e]
        nm = re.search(r'<div class="stratName [^"]*"><span>(.*?)</span>', wrapper, re.S)
        if not nm:
            continue
        name = text_of(nm.group(1))
        fluff_m = re.search(r'<p class="ShowFluff[^"]*">(.*?)</p>', wrapper, re.S)
        fluff = text_of(fluff_m.group(1)) if fluff_m else None
        body_html = re.sub(r'<div class="stratName [^"]*">.*?</div>', " ", wrapper, flags=re.S)
        body = text_of(body_html, drop_fluff=True)
        out.append((name, body, fluff))
    return out


def parse_faction_rules(content):
    section = section_between(content, "Faction-Rules")
    if section is None:
        return []
    rules = []
    h3s = list(re.finditer(r"<h3\b[^>]*>(.*?)</h3>", section, re.S))
    for i, hm in enumerate(h3s):
        name = text_of(hm.group(1))
        body_start = hm.end()
        body_end = h3s[i + 1].start() if i + 1 < len(h3s) else len(section)
        body = text_of(section[body_start:body_end], drop_fluff=True, multiline=True)
        if name:
            rules.append({"name": {"en": name, "zh": None}, "text": {"en": body or None, "zh": None}})
    return rules


def parse_tokens(content):
    section = section_between(content, "Marker-Token-Guide")
    if section is None:
        return []
    tokens = []
    for m in re.finditer(r'text-align:center">([^<]*)</div>', section):
        name = text_of(m.group(1))
        if name:
            tokens.append({"name": {"en": name, "zh": None}, "text": None})
    return tokens


def parse_faq(content):
    section = section_between(content, "FAQ")
    if section is None:
        return [], False
    qs = [text_of(m.group(1)) for m in re.finditer(
        r'class="faq_Q">\s*Q:\s*</td><td[^>]*>(.*?)</td>', section, re.S)]
    ans = [text_of(m.group(1)) for m in re.finditer(
        r'class="faq_A">\s*A:\s*</td><td[^>]*>(.*?)</td>', section, re.S)]
    faq = []
    for i, q in enumerate(qs):
        a = ans[i] if i < len(ans) else None
        faq.append({"q": {"en": q or None, "zh": None}, "a": {"en": a or None, "zh": None}})
    return faq, True


def parse_archetypes(content, notes):
    m = re.search(r'<div class="archetype">(.*?)</div>', content, re.S)
    if not m:
        notes.append("未找到 Archetype 行 -> archetypes 为空")
        return []
    txt = text_of(m.group(1))
    txt = re.sub(r"^Archetype:\s*", "", txt)
    return [{"en": a.strip(), "zh": None} for a in txt.split("/") if a.strip()]


def parse_team_html(page_html, slug, url, fetched_date, faction_en, nav_name, notes,
                    grand_faction_en=None, classified=None):
    """把一页 Wahapedia 队页 HTML 解析成目标 JSON 对象。纯函数、确定性。"""
    content_m = re.search(r'<h1 class="page_header">', page_html)
    if not content_m:
        raise ValueError("页面缺少 <h1 class=\"page_header\">，可能不是队页")
    content_start = content_m.start()
    tpl_m = re.search(r'<div class="tooltip_templates">', page_html[content_start:])
    content_end = content_start + tpl_m.start() if tpl_m else len(page_html)
    content = page_html[content_start:content_end]

    h1m = re.search(r'<h1 class="page_header"><span class="page_header_span">(.*?)</span>',
                    content, re.S)
    name_en = text_of(h1m.group(1)) if h1m else None
    if name_en and nav_name and name_en != nav_name:
        notes.append(f"导航名'{nav_name}'与页内 h1'{name_en}'不一致")

    sha = hashlib.sha256(page_html.encode("utf-8")).hexdigest()
    faq, faq_section_found = parse_faq(content)
    if not faq:
        notes.append("页面无 FAQ 区块或区块无条目 -> faq=[]")

    def _nv_items(section, cls, with_cp):
        items = []
        for n, t, f in parse_name_value_blocks(section or "", cls):
            item = {"name": {"en": n, "zh": None}}
            if with_cp:
                item["cp_cost"] = None
            item["text"] = {"en": t or None, "zh": None}
            item["fluff"] = {"en": f or None, "zh": None}
            items.append(item)
        return items

    return {
        "schema_version": SCHEMA_VERSION,
        "slug": slug,
        "source": "wahapedia",
        "provenance": {
            "url": url,
            "fetched": fetched_date,
            "sha256_html": sha,
            "html_bytes": len(page_html.encode("utf-8")),
            "parser": PARSER_ID,
        },
        "name": {"en": name_en, "zh": None},
        "faction": {"en": faction_en, "zh": None},
        "grandFaction": {"en": grand_faction_en, "zh": None},
        "season": None,
        "classified": classified,
        "archetypes": parse_archetypes(content, notes),
        "operatives": parse_operatives(content, slug, notes),
        "faction_rules": parse_faction_rules(content),
        "ploys": {
            "strategy": _nv_items(section_between(content, "Strategy-Ploys"),
                                  "stratStrategicPloy", True),
            "firefight": _nv_items(section_between(content, "Firefight-Ploys"),
                                   "stratTacticalPloy", True),
        },
        "equipment": {
            "faction": _nv_items(section_between(content, "Faction-Equipment"),
                                 "stratEquipment", False),
        },
        "tokens": parse_tokens(content),
        "faq": faq,
        "notes": notes,
    }


# ---------------------------------------------------------------- 主流程

def load_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def dump_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description="抓取并解析 Wahapedia KT3 队页为结构化 JSON")
    ap.add_argument("--slugs", help="仅处理这些 slug（逗号分隔）")
    ap.add_argument("--force", action="store_true", help="已存在也重新抓取")
    ap.add_argument("--offline-sample", help="解析本地 HTML 文件（离线调试），配合 --slug")
    ap.add_argument("--slug", help="配合 --offline-sample 指定 slug（默认从文件名推断）")
    args = ap.parse_args(argv)

    log_path = OUT_DIR / "_fetch_log.json"
    index_path = OUT_DIR / "_index.json"
    old_log = load_json(log_path) or {"source": "wahapedia", "entries": []}
    old_index = load_json(index_path) or {}
    log_entries = old_log.get("entries", [])
    index_teams = {t["slug"]: t for t in old_index.get("teams", [])
                   if isinstance(t, dict) and t.get("slug")}

    fetched_date = time.strftime("%Y-%m-%d", time.gmtime())  # UTC，与契约一致
    ok_count = err_count = skip_count = 0
    expected = old_index.get("expected_team_count")

    if args.offline_sample:
        sample = Path(args.offline_sample)
        raw = sample.read_bytes()
        page_html = raw.decode("utf-8", errors="replace")
        slug = args.slug or re.sub(r".*?([a-z0-9-]+)\.html?$", r"\1", sample.name)
        notes = [f"HTML 来源: 离线样本 {sample}（sha256 为该文件）"]
        team = parse_team_html(page_html, slug, f"{BASE_URL}/kill-team3/kill-teams/{slug}/",
                               fetched_date, None, None, notes)
        out_path = TEAMS_DIR / f"{slug}.json"
        dump_json(out_path, team)
        index_teams[slug] = {
            "slug": slug,
            "name_en": team["name"]["en"],
            "faction_en": team["faction"]["en"],
            "status": "ok (offline sample)",
            "html_bytes": team["provenance"]["html_bytes"],
            "sha256_html": team["provenance"]["sha256_html"],
            "json_bytes": out_path.stat().st_size,
        }
        log_entries.append({
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "url": f"file://{sample.resolve()}",
            "attempt": 1, "status": "ok", "http_status": None,
            "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
            "elapsed_ms": 0, "error": None,
        })
        print(f"offline: {slug} -> {out_path} ({out_path.stat().st_size} B)")
    else:
        teams = discover_teams(log_entries)
        if not teams:
            print("FATAL: 无法从 nav.html 取到队伍列表，不猜测 slug，退出。", file=sys.stderr)
            _write_meta(index_path, log_path, index_teams, log_entries, old_index, old_log)
            return 2
        expected = len(teams)
        print(f"nav: 取到 {expected} 个队 slug")
        if expected != 50:
            print(f"  !! 预期 50 个，实际 {expected} 个；如实记录，不猜测。", file=sys.stderr)

        if args.slugs:
            wanted = [s.strip() for s in args.slugs.split(",") if s.strip()]
            by_slug = {t["slug"]: t for t in teams}
            missing = [s for s in wanted if s not in by_slug]
            if missing:
                print(f"  !! 这些 slug 不在 nav 列表里，跳过: {', '.join(missing)}", file=sys.stderr)
            teams = [by_slug[s] for s in wanted if s in by_slug]

        for t in teams:
            slug = t["slug"]
            out_path = TEAMS_DIR / f"{slug}.json"
            if out_path.exists() and not args.force:
                print(f"skip {slug}（已存在，--force 可覆盖）")
                skip_count += 1
                continue
            print(f"fetch {slug} ...")
            raw = http_get(t["url"], log_entries)
            if raw is None:
                index_teams[slug] = {
                    "slug": slug, "name_en": t["name_en_nav"], "faction_en": t["faction_en"],
                    "status": "error: fetch failed after retry",
                    "html_bytes": None, "sha256_html": None, "json_bytes": None,
                }
                err_count += 1
                continue
            page_html = raw.decode("utf-8", errors="replace")
            notes = []
            try:
                team = parse_team_html(page_html, slug, t["url"], fetched_date,
                                       t["faction_en"], t["name_en_nav"], notes,
                                       t.get("grand_faction_en"), t.get("classified"))
            except ValueError as exc:
                index_teams[slug] = {
                    "slug": slug, "name_en": t["name_en_nav"], "faction_en": t["faction_en"],
                    "status": f"error: parse failed ({exc})",
                    "html_bytes": len(raw), "sha256_html": hashlib.sha256(raw).hexdigest(),
                    "json_bytes": None,
                }
                err_count += 1
                continue
            dump_json(out_path, team)
            index_teams[slug] = {
                "slug": slug,
                "name_en": team["name"]["en"],
                "faction_en": team["faction"]["en"],
                "grand_faction_en": team["grandFaction"]["en"],
                "classified": team["classified"],
                "status": "ok",
                "html_bytes": team["provenance"]["html_bytes"],
                "sha256_html": team["provenance"]["sha256_html"],
                "json_bytes": out_path.stat().st_size,
            }
            ok_count += 1
            print(f"  ok: {team['name']['en']} ops={len(team['operatives'])} "
                  f"notes={len(notes)} -> {out_path.stat().st_size} B")

    _write_meta(index_path, log_path, index_teams, log_entries, old_index, old_log,
                expected_count=expected)
    print(f"done: ok={ok_count} skip={skip_count} error={err_count}")
    return 0 if err_count == 0 else 1


def _write_meta(index_path, log_path, index_teams, log_entries, old_index, old_log,
                expected_count=None):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    teams_list = sorted(index_teams.values(), key=lambda t: t["slug"])
    index = {
        "schema_version": "kt-teams-index/1",
        "source": "wahapedia",
        "generated": time.strftime("%Y-%m-%d"),
        "expected_team_count": expected_count if expected_count is not None
        else old_index.get("expected_team_count"),
        "teams": teams_list,
    }
    dump_json(index_path, index)
    dump_json(log_path, {"source": "wahapedia", "entries": log_entries})


if __name__ == "__main__":
    sys.exit(main())
