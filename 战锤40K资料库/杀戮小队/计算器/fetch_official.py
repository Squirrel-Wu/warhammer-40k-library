#!/usr/bin/env python3
"""fetch_official.py — 取回 warcom 官方 Kill Team 队伍规则 PDF，抽取逐字文本存档。

纪律：
- 只发 GET（curl -sL，含 -D 抓响应头，不做 HEAD）；每秒最多 1 个请求。
- 下载的 PDF 属不可信数据：只落盘到 计算器/_scratch/official_pdf/ 做文本抽取
  （curl/pdftotext/pdfinfo/file 全部以路径参数调用，无 shell），运行结束删除整个临时目录。
- 纯标准库；可重复运行：输出已存在且未加 --force 时跳过下载，_index/_fetch_log 不变。
- 不编数据：索引里找不到的如实列出；抽取失败如实标注。

用法:
    python3 -I fetch_official.py [--force] [--only slug1,slug2]

输出:
    kt_data/official/<slug>.txt      每队一份（5 行元数据 + RAW 段 + LAYOUT 段）
    kt_data/official/mission-packs-update-log.txt
    kt_data/official/killzone-tomb-world-update-log.txt
    kt_data/official/_index.json
    kt_data/official/_fetch_log.json
"""

import argparse
import copy
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
KT_DIR = os.path.dirname(SCRIPT_DIR)  # .../杀戮小队/
INDEX_FILE = os.path.join(KT_DIR, "下载PDF_2026-12",
                          "01_warcom_kill_team_downloads_index_2026-12-25.txt")
SITE_INDEX = os.path.join(SCRIPT_DIR, "kt_data", "site", "_index.json")
OUT_DIR = os.path.join(SCRIPT_DIR, "kt_data", "official")
SCRATCH = os.path.join(SCRIPT_DIR, "_scratch", "official_pdf")
CORE_UE_TXT = os.path.join(KT_DIR, "下载PDF_2026-12", "_core",
                           "universal_equipment_20261202.txt")

UA = "Mozilla/5.0"
CURL_MAX_TIME = "500"

# 队伍规则文档的文件名特征（英文队规有多种命名形态）
TEAMRULE_KEYWORDS = ("team_rules", "teamrules", "online_rules")
# 构建 slug 匹配 token 时丢弃的无信息 token（两侧同弃）
STOP = {"kill", "killl", "killteam", "kt", "team", "teams", "rule", "rules",
        "online", "teamrules", "of", "the"}
HASH_RE = re.compile(r"^[a-z0-9]{10}$")          # warcom 文件名尾部两个随机段
DATE_TOK_RE = re.compile(r"^\d{2}-\d{2}$")
LINE_RE = re.compile(r"^\[(\d{2}/\d{2}/\d{4})\] \(upd:(\d{2}/\d{2}/\d{4})\) (.*) \| (\S+)$")


def now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def today():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def singularize(tok):
    if len(tok) > 4 and tok.endswith("ies"):
        return tok[:-3] + "y"  # legionaries → legionary
    if len(tok) > 3 and tok.endswith("s"):
        return tok[:-1]
    return tok


def parse_downloads_index(path):
    entries = []
    with open(path, encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            m = LINE_RE.match(line.rstrip("\n"))
            if m:
                date, upd, label, url = m.groups()
                entries.append({"lineno": lineno, "date": date, "upd": upd,
                                "label": label, "url": url})
    return entries


def team_tokens_from_url(url):
    """从 warcom 文件名提取队名 token（小写、单数化、去关键词/哈希段）。
    返回 (tokens, filename_version_DD-MM or None, stem)。非 PDF 文件名返回 (None,...)。"""
    base = url.rsplit("/", 1)[-1]
    if not base.endswith(".pdf"):
        return None, None, None
    stem = base[:-4].lower()
    # 先剥掉语言（可选日期）前缀再按 '-' 切，日期里的 '-' 不参与切分
    fv = None
    m = re.match(r"^eng_(\d{2}-\d{2})_", stem)
    if m:
        fv = m.group(1)
        stem = stem[m.end():]
    else:
        m2 = re.match(r"^eng_", stem)
        if m2:
            stem = stem[m2.end():]
    parts = stem.split("-")
    # 去尾部最多两个哈希段
    for _ in range(2):
        if parts and HASH_RE.match(parts[-1]):
            parts.pop()
    tokens = []
    for tok in parts:
        for piece in tok.split("_"):
            if not piece or piece in STOP or DATE_TOK_RE.match(piece):
                continue
            if piece.startswith("eng"):
                continue
            tokens.append(singularize(piece))
    return tokens, fv, base[:-4]


def slug_tokens(slug):
    return [singularize(p) for p in slug.split("-") if p not in STOP]


def iso_from_upd(upd):
    d, m, y = upd.split("/")
    return f"{y}-{m}-{d}"


def match_entries(entries, slugs):
    """把索引里的英文队规条目映射到数据集 slug。
    返回 (by_slug, unmatched, dup_notes)。"""
    by_slug = {}
    unmatched = []
    for e in entries:
        stem_gate = e["url"].rsplit("/", 1)[-1].lower()
        if not stem_gate.endswith(".pdf"):
            continue
        if not any(k in stem_gate for k in TEAMRULE_KEYWORDS):
            continue  # 只取队伍规则类文档
        if "/eng_" not in e["url"]:
            continue  # 只取英文
        tokens, fv, stem = team_tokens_from_url(e["url"])
        if tokens is None or not tokens:
            unmatched.append({"filename": stem + ".pdf", "url": e["url"],
                              "lineno": e["lineno"], "reason": "无法解析队名 token"})
            continue
        hit = None
        for slug in slugs:
            if tokens == slug_tokens(slug):
                hit = slug
                break
        if hit is None:
            unmatched.append({"filename": stem + ".pdf", "url": e["url"],
                              "lineno": e["lineno"],
                              "reason": "token=" + "/".join(tokens) + " 对不上任何 slug"})
            continue
        by_slug.setdefault(hit, []).append(dict(e, filename_version=fv, stem=stem))
    dup_notes = []
    for slug, lst in by_slug.items():
        if len(lst) > 1:
            lst.sort(key=lambda x: iso_from_upd(x["upd"]))
            keep = lst[-1]
            dup_notes.append({"slug": slug,
                              "kept": keep["url"],
                              "others": [x["url"] for x in lst[:-1]]})
            by_slug[slug] = [keep]
    return by_slug, unmatched, dup_notes


def parse_curl_headers(hdr_path):
    out = {"status": None, "content_length": None, "last_modified": None,
           "content_range": None}
    try:
        with open(hdr_path, encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError:
        return out
    status = None
    for line in text.splitlines():
        if line.startswith("HTTP/"):
            parts = line.split()
            if len(parts) >= 2:
                try:
                    status = int(parts[1])
                except ValueError:
                    pass
        low = line.lower()
        if low.startswith("content-length:"):
            try:
                out["content_length"] = int(line.split(":", 1)[1].strip())
            except ValueError:
                pass
        elif low.startswith("content-range:"):
            out["content_range"] = line.split(":", 1)[1].strip()
        elif low.startswith("last-modified:"):
            out["last_modified"] = line.split(":", 1)[1].strip()
    out["status"] = status
    return out


def probe_pdf_size(url, log):
    """区间 GET（Range: 0-0，仍是一次 GET）探测 PDF 总字节数，正文丢弃到 /dev/null。
    返回 (total_bytes or None, rec)。"""
    time.sleep(1.0)
    hdr_path = os.path.join(SCRATCH, "probe.headers.txt")
    p = subprocess.run(
        ["curl", "-sL", "-r", "0-0", "-A", UA, "--max-time", "120",
         "-D", hdr_path, "-o", os.devnull, url],
        capture_output=True, text=True)
    headers = parse_curl_headers(hdr_path)
    total = None
    cr = headers.get("content_range")
    if cr and "/" in cr:
        tail = cr.rsplit("/", 1)[1].strip()
        if tail.isdigit():
            total = int(tail)
    if total is None and isinstance(headers.get("content_length"), int) \
            and headers.get("status") == 200:
        total = headers["content_length"]  # 服务器不支持 Range 时即为全长
    rec = {"time": now_iso(), "url": url, "attempt": 1, "mode": "range_probe",
           "http_status": headers.get("status"),
           "content_length": headers.get("content_length"),
           "content_range": cr, "bytes": 0, "file_type": None,
           "sha256": None, "ok": total is not None, "probed_total": total,
           "curl_exit": p.returncode}
    log["requests"].append(rec)
    return total, rec


def curl_get(url, pdf_path, hdr_path, log):
    """GET 下载（1 req/s），校验大小与 PDF 魔数，损坏删除重下（不做续传）。
    返回 (rec, headers, failed)。"""
    rec = {"time": now_iso(), "url": url, "attempt": None, "http_status": None,
           "content_length": None, "bytes": 0, "file_type": None,
           "sha256": None, "ok": False}
    headers = {}
    for attempt in range(1, 4):
        time.sleep(1.0)
        if os.path.exists(pdf_path):
            os.remove(pdf_path)
        p = subprocess.run(
            ["curl", "-sL", "-A", UA, "--max-time", CURL_MAX_TIME,
             "-D", hdr_path, "-o", pdf_path, url],
            capture_output=True, text=True)
        headers = parse_curl_headers(hdr_path)
        size = os.path.getsize(pdf_path) if os.path.exists(pdf_path) else 0
        rec = {"time": now_iso(), "url": url, "attempt": attempt,
               "http_status": headers.get("status"),
               "content_length": headers.get("content_length"),
               "bytes": size, "file_type": None, "sha256": None, "ok": False}
        good = p.returncode == 0 and size > 0 and rec["http_status"] == 200
        if good and isinstance(rec["content_length"], int):
            good = size == rec["content_length"]
        if good:
            magic_ok = False
            try:
                with open(pdf_path, "rb") as f:
                    magic_ok = f.read(5) == b"%PDF-"
            except OSError:
                pass
            ft = subprocess.run(["file", "-b", pdf_path],
                                capture_output=True, text=True).stdout.strip()
            rec["file_type"] = ft
            good = magic_ok and "PDF" in ft
        rec["ok"] = good
        if good:
            rec["sha256"] = sha256_file(pdf_path)
            log["requests"].append(rec)
            return rec, headers, False
        log["requests"].append(rec)
        if os.path.exists(pdf_path):
            os.remove(pdf_path)  # 坏件删除，绝不续传拼接
    return rec, headers, True


def extract_pdf(pdf_path):
    """pdfinfo 页数 + pdftotext 两种模式。返回 (pages, raw_text, layout_text, errors)。"""
    errors = []
    pages = None
    info = subprocess.run(["pdfinfo", pdf_path], capture_output=True, text=True)
    m = re.search(r"^Pages:\s+(\d+)", info.stdout, re.M)
    if m:
        pages = int(m.group(1))
    else:
        errors.append("pdfinfo 无页数")
    raw_out = pdf_path + ".raw.txt"
    lay_out = pdf_path + ".layout.txt"
    r1 = subprocess.run(["pdftotext", "-raw", pdf_path, raw_out],
                        capture_output=True, text=True)
    r2 = subprocess.run(["pdftotext", "-layout", pdf_path, lay_out],
                        capture_output=True, text=True)
    raw = lay = ""
    if r1.returncode == 0 and os.path.exists(raw_out):
        with open(raw_out, encoding="utf-8", errors="replace") as f:
            raw = f.read()
    else:
        errors.append("pdftotext -raw 失败: " + (r1.stderr or "").strip()[:200])
    if r2.returncode == 0 and os.path.exists(lay_out):
        with open(lay_out, encoding="utf-8", errors="replace") as f:
            lay = f.read()
    else:
        errors.append("pdftotext -layout 失败: " + (r2.stderr or "").strip()[:200])
    for p in (raw_out, lay_out):
        if os.path.exists(p):
            os.remove(p)
    return pages, raw, lay, errors


def build_txt(dest, meta, raw, layout):
    five = [
        "source_url: " + meta["url"],
        "index_upd: " + meta["upd"] + " (filename_version: " +
            (meta.get("filename_version") or "none") + ")",
        "http_last_modified: " + (meta.get("last_modified") or "none"),
        "pdf_sha256: " + (meta.get("sha256") or "none"),
        "pdf_pages: " + str(meta.get("pages") if meta.get("pages") is not None else "unknown"),
    ]
    body = "\n".join(five) + "\n===== RAW =====\n" + raw
    if not body.endswith("\n"):
        body += "\n"
    body += "===== LAYOUT =====\n" + layout
    if not body.endswith("\n"):
        body += "\n"
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write(body)


def content_checks(raw, layout):
    both = (raw + "\n" + layout).lower()
    return {
        "has_apl": "APL" in raw or "APL" in layout,
        "has_strategy_ploys": "strategy ploys" in both,
        "has_firefight_ploys": "firefight ploys" in both,
    }


def load_json(path):
    if os.path.exists(path):
        try:
            with open(path, encoding="utf-8") as f:
                return json.load(f)
        except (OSError, ValueError):
            return None
    return None


def dump_if_changed(path, obj):
    text = json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    try:
        with open(path, encoding="utf-8") as f:
            if f.read() == text:
                return False
    except OSError:
        pass
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return True


def entry_rebuild_from_txt(txt_path, name, log):
    """兜底：txt 在而旧索引条目缺失/不全时，从 txt 元数据头 + 正文重建完整条目；
    PDF 字节数用区间 GET 探测（正文丢弃）。"""
    entry = {"slug_or_doc": name, "txt_file": os.path.basename(txt_path),
             "status": "ok"}
    notes = []
    try:
        with open(txt_path, encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError:
        return {"slug_or_doc": name, "txt_file": os.path.basename(txt_path),
                "status": "unreadable_txt"}
    for line in text.splitlines()[:5]:
        if line.startswith("source_url: "):
            entry["url"] = line[len("source_url: "):]
        elif line.startswith("index_upd: "):
            rest = line[len("index_upd: "):]
            entry["index_upd"] = rest.split(" (filename_version")[0]
            m = re.search(r"filename_version: ([\d-]+|none)", rest)
            fv = m.group(1) if m else None
            entry["filename_version"] = None if fv == "none" else fv
        elif line.startswith("http_last_modified: "):
            lm = line[len("http_last_modified: "):]
            entry["last_modified"] = None if lm == "none" else lm
        elif line.startswith("pdf_sha256: "):
            sha = line[len("pdf_sha256: "):]
            entry["sha256"] = None if sha == "none" else sha
        elif line.startswith("pdf_pages: "):
            pp = line[len("pdf_pages: "):]
            entry["pages"] = int(pp) if pp.isdigit() else None
    entry["version_date"] = version_date(entry.get("filename_version"),
                                         entry.get("index_upd", ""))
    raw = lay = ""
    m1 = text.find("===== RAW =====")
    m2 = text.find("===== LAYOUT =====")
    if m1 >= 0 and m2 > m1:
        raw = text[m1 + len("===== RAW ====="):m2]
        lay = text[m2 + len("===== LAYOUT ====="):]
    entry["checks"] = content_checks(raw, lay)
    entry["text_bytes"] = os.path.getsize(txt_path)
    if entry.get("url"):
        total, _ = probe_pdf_size(entry["url"], log)
        if total is None:
            notes.append("区间 GET 探测 PDF 总字节数失败")
        entry["pdf_bytes"] = total
    else:
        notes.append("txt 头缺 source_url，无法探测 PDF 字节数")
        entry["pdf_bytes"] = None
    entry["status"] = "ok" if not notes else "ok_metadata_recovered_with_gaps"
    if notes:
        entry["recovery_notes"] = notes
    return entry


def process_target(name, url, upd, fv, out_txt, force, old_entry, log):
    """下载（或跳过）+ 抽取，返回 (entry, skipped, failed)。"""
    if os.path.exists(out_txt) and not force:
        if old_entry and old_entry.get("pdf_bytes") is not None \
                and old_entry.get("checks"):
            # 原样保留旧条目（含 status），保证无 --force 重跑零改动
            return copy.deepcopy(old_entry), True, False
        # 旧条目缺失或不全（无 pdf_bytes/checks）：从 txt 头 + 区间 GET 重建
        entry = entry_rebuild_from_txt(out_txt, name, log)
        return entry, True, False
    pdf_path = os.path.join(SCRATCH, name + ".pdf")
    hdr_path = os.path.join(SCRATCH, name + ".headers.txt")
    rec, headers, failed = curl_get(url, pdf_path, hdr_path, log)
    if failed:
        entry = {"slug_or_doc": name, "url": url, "index_upd": upd,
                 "filename_version": fv, "status": "download_failed",
                 "txt_file": os.path.basename(out_txt)}
        return entry, False, True
    pages, raw, lay, errors = extract_pdf(pdf_path)
    sha = rec["sha256"]
    pdf_bytes = rec["bytes"]
    lm = headers.get("last_modified")
    meta = {"url": url, "upd": upd, "filename_version": fv,
            "last_modified": lm, "sha256": sha, "pages": pages}
    build_txt(out_txt, meta, raw, lay)
    text_bytes = os.path.getsize(out_txt)
    checks = content_checks(raw, lay)
    entry = {
        "slug_or_doc": name, "url": url, "index_upd": upd,
        "filename_version": fv, "version_date": version_date(fv, upd),
        "last_modified": lm, "sha256": sha, "pdf_bytes": pdf_bytes,
        "pages": pages, "text_bytes": text_bytes,
        "txt_file": os.path.basename(out_txt),
        "checks": checks, "extraction_errors": errors,
        "status": "ok" if not errors else "extraction_partial",
    }
    if pdf_path and os.path.exists(pdf_path):
        os.remove(pdf_path)
    return entry, False, False


def version_date(fv, upd):
    """文件名 eng_DD-MM_ 前缀 + 索引 upd 的年份 → ISO；无前缀则用 upd。"""
    iso_upd = iso_from_upd(upd)
    if not fv:
        return iso_upd
    fdd, fmm = fv.split("-")
    y = iso_upd[:4]
    mismatch = not (upd.startswith(fdd + "/" + fmm + "/"))
    return f"{y}-{fmm}-{fdd}" + ("?" if mismatch else "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true",
                    help="已存在的输出也重新下载并覆盖")
    ap.add_argument("--only", default=None,
                    help="只处理指定 slug（逗号分隔）；文档仍按规则处理")
    args = ap.parse_args()

    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(SCRATCH, exist_ok=True)

    with open(SITE_INDEX, encoding="utf-8") as f:
        site = json.load(f)
    teams_meta = [(t["slug"], t["name"]["en"]) for t in site["teams"]]
    slugs = [s for s, _ in teams_meta]
    names = dict(teams_meta)

    entries = parse_downloads_index(INDEX_FILE)
    by_slug, unmatched, dup_notes = match_entries(entries, slugs)

    old_index = load_json(os.path.join(OUT_DIR, "_index.json")) or {}
    old_log = load_json(os.path.join(OUT_DIR, "_fetch_log.json")) or {}
    old_teams = old_index.get("teams", {})
    old_docs = old_index.get("docs", {})

    log = {
        "fetched": today(),
        "tool": "fetch_official.py/1",
        "requests": [],
        "summary": {},
    }

    only = set(args.only.split(",")) if args.only else None

    teams_out = {}
    skipped = []
    failed = []
    fetched = []
    for slug, en in teams_meta:
        if only and slug not in only:
            # --only 模式：未选中的队原样保留旧索引条目，绝不让局部重跑覆盖全局索引
            if slug in old_teams:
                teams_out[slug] = copy.deepcopy(old_teams[slug])
                skipped.append(slug)
            continue
        cand = by_slug.get(slug)
        out_txt = os.path.join(OUT_DIR, slug + ".txt")
        if not cand:
            teams_out[slug] = {"slug_or_doc": slug, "name_en": en,
                               "status": "no_pdf_in_index",
                               "note": "索引无此队的英文队伍规则 PDF",
                               "txt_file": slug + ".txt"}
            failed.append(slug)
            continue
        e = cand[0]
        entry, did_skip, did_fail = process_target(
            slug, e["url"], e["upd"], e.get("filename_version"),
            out_txt, args.force, old_teams.get(slug), log)
        entry["name_en"] = en
        teams_out[slug] = entry
        if did_skip:
            skipped.append(slug)
        elif did_fail:
            failed.append(slug)
        else:
            fetched.append(slug)

    # ---- 文档类 ----
    docs_out = {}
    doc_specs = [
        ("mission-packs-update-log", "eng_mission_packs_update_log"),
        ("killzone-tomb-world-update-log", "eng_killzone_tomb_world_update_log"),
    ]
    for doc_name, needle in doc_specs:
        cands = [e for e in entries if needle in e["url"]]
        out_txt = os.path.join(OUT_DIR, doc_name + ".txt")
        if not cands:
            docs_out[doc_name] = {"slug_or_doc": doc_name,
                                  "status": "no_pdf_in_index"}
            failed.append(doc_name)
            continue
        cands.sort(key=lambda x: iso_from_upd(x["upd"]))
        e = cands[-1]
        fv = None
        m = re.search(r"eng_(\d{2}-\d{2})_", e["url"].rsplit("/", 1)[-1])
        if m:
            fv = m.group(1)
        entry, did_skip, did_fail = process_target(
            doc_name, e["url"], e["upd"], fv, out_txt,
            args.force, old_docs.get(doc_name), log)
        docs_out[doc_name] = entry
        if did_skip:
            skipped.append(doc_name)
        elif did_fail:
            failed.append(doc_name)
        else:
            fetched.append(doc_name)

    # Universal Equipment：_core 已有文本版则不重复抓取
    if os.path.exists(CORE_UE_TXT):
        docs_out["universal-equipment"] = {
            "slug_or_doc": "universal-equipment",
            "status": "already_archived_in_core",
            "file": "下载PDF_2026-12/_core/universal_equipment_20261202.txt",
            "note": "_core 已有 02-12 版文本存档，按任务要求不重复抓取",
        }
    else:
        cands = [e for e in entries if "eng_02-12_kt_key_downloads_universal_equipment" in e["url"]]
        out_txt = os.path.join(OUT_DIR, "universal-equipment.txt")
        if cands:
            e = cands[0]
            entry, did_skip, did_fail = process_target(
                "universal-equipment", e["url"], e["upd"], "02-12",
                out_txt, args.force, old_docs.get("universal-equipment"), log)
            docs_out["universal-equipment"] = entry
            if did_fail:
                failed.append("universal-equipment")
            elif not did_skip:
                fetched.append("universal-equipment")

    index_out = {
        "schema_version": "kt-official/1",
        "generated": today(),
        "source_index": "下载PDF_2026-12/01_warcom_kill_team_downloads_index_2026-12-25.txt",
        "team_count": len(teams_meta),
        "teams": teams_out,
        "docs": docs_out,
        "unmatched_index_entries": unmatched,
        "dup_entries": dup_notes,
    }
    # 请求日志累加：保留历史请求，不做整表替换
    if old_log.get("requests"):
        merged_requests = list(old_log["requests"]) + list(log["requests"])
    else:
        merged_requests = list(log["requests"])
    log["requests"] = merged_requests
    n_req = len(log["requests"])
    log["summary"] = {
        "requests_total": n_req,
        "retries": sum(1 for r in merged_requests
                       if r.get("mode") != "range_probe" and r.get("attempt", 1) > 1),
        "failures": sum(1 for r in merged_requests if not r.get("ok")),
        "range_probes": sum(1 for r in merged_requests
                            if r.get("mode") == "range_probe"),
        "fetched_now": len(fetched),
        "skipped_existing": len(skipped),
        "failed_targets": len(failed),
    }

    i_changed = dump_if_changed(os.path.join(OUT_DIR, "_index.json"), index_out)
    l_changed = dump_if_changed(os.path.join(OUT_DIR, "_fetch_log.json"), log)

    # ---- 收尾：删除临时 PDF 目录 ----
    shutil.rmtree(SCRATCH, ignore_errors=True)

    # ---- 控制台报告 ----
    print("== fetch_official ==")
    print("requests:", n_req, "fetched:", len(fetched),
          "skipped:", len(skipped), "failed:", len(failed))
    if fetched:
        print("fetched_now:", ", ".join(fetched))
    if failed:
        print("FAILED:", ", ".join(failed))
    if unmatched:
        print("unmatched index entries:")
        for u in unmatched:
            print("  -", u["filename"], "|", u["reason"])
    if dup_notes:
        print("duplicate english entries (kept latest):")
        for d in dup_notes:
            print("  -", d["slug"])
    print("_index.json changed:", i_changed, "| _fetch_log.json changed:", l_changed)
    # 完整性抽查表
    print("== per-team checks ==")
    for slug in sorted(teams_out):
        t = teams_out[slug]
        if t.get("status") != "ok":
            print(f"  {slug}: status={t.get('status')}")
            continue
        c = t.get("checks", {})
        flags = []
        if not c.get("has_apl"):
            flags.append("no_APL")
        if not c.get("has_strategy_ploys"):
            flags.append("no_STRATEGY_PLOYS")
        if not c.get("has_firefight_ploys"):
            flags.append("no_FIREFIGHT_PLOYS")
        if t.get("extraction_errors"):
            flags.append("extract_err")
        print(f"  {slug}: pages={t.get('pages')} ver={t.get('version_date')} "
              f"text={t.get('text_bytes')}" + ("  [" + ",".join(flags) + "]" if flags else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
