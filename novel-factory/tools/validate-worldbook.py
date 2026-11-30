#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""validate-worldbook.py —— 世界书条目校验（Phase 2c 生成层强制）

用法：
    python3 tools/validate-worldbook.py [条目目录]
    缺省目录：bible/worldbook/system-447。目录参数化，各分册复用。

模板路由（v7 升级）：
    条目头部"模板：地点/势力/概念/2200端"声明行决定字段集；
    system-447 分册首批 11 条无声明行，默认按"地点"校验（豁免）；
    其余分册缺"模板："声明行 = 结构 FAIL；2200端豁免"所属星系"行。

三条断言（任一阻断失败 → 退出码 1；全绿 → 退出码 0）：
  a) 结构断言：按模板校验字段标题齐全（worldbook-standard.md 第二/三/四/五节口径；
     标题按前缀匹配，允许括号后缀如"组织结构（种群与社会结构）"）
     + 元数据行（状态/所属批次/创建/最近校订）+ 尾部验收注释；
  b) 黑名单断言：阻断级旧名词零残留（naming-styleguide.md 新旧对照总表废除项，
     命中即 FAIL）；警告级（"渊""旧伤"日常语义易误伤）只报不改；
     另有 v1 直译型号正则警告（规则1 v2 残留，如"拖-1 型"，人工复核不阻断）；
  c) 白名单断言：正则 447-\\d+[a-z]? 提取的天体目录号仅允许
     447-2 / 447-2a / 447-4 / 447-4a（galaxy-map.md 舞台登记口径）；
     其他星系天体编号尚未开登记，出现即 FAIL → 走待拍板登记后重跑。
"""

import re
import sys
from pathlib import Path

COMMON_META = ["状态：", "所属批次：", "创建：", "最近校订："]
STAR_LINE = "所属星系："
EXEMPT_DEFAULT_DIR = "system-447"  # 首批无模板声明行，默认按地点校验
TEMPLATE_NAMES = "地点/势力/概念/2200端"
TEMPLATE_PATTERN = re.compile(r"^模板：\s*(\S+)", flags=re.M)

# 字段标题前缀集（worldbook-standard.md 第二/三/四/五节）
TEMPLATES = {
    "地点": [
        "**定位一句话", "**聚落分级", "**地理风貌", "**风土人情",
        "**特色设施", "**军事风格", "**经济支柱", "**玩家端呈现",
    ],
    "势力": [
        "**定位一句话", "**起源沿革", "**组织结构", "**聚落与殖民星数量",
        "**军事实力", "**经济模式", "**对主角势力态度谱系", "**代表人物占位",
    ],
    "概念": [
        "**一句话定义", "**机制规则", "**三视角认知差", "**关联伏笔", "**首现与解封",
    ],
    "2200端": [
        "**条目定位", "**玩家侧事实", "**悬案素材库", "**语感样本",
        # "玩家群体生态"仅生态类必填，不列入强制
    ],
}

ACCEPT_NOTE = "<!-- 验收："

BLOCKLIST = [
    "烛龙", "析木", "昆吾", "玄枵", "戌天", "垄川", "霜港", "静默船坞",
    "壤星", "碎冕带", "砾月", "渊卫星", "断缆帮", "炉压", "斥幕", "战列席",
    "残臂驻防司令部",  # v8 废除（黑称不自用）→尾段驻防司令部；"残臂""残臂星区""残臂军"不拦
]
WARNLIST = ["渊", "旧伤"]
# v1"中文功能字-代次"直译型号残留（规则1 v2 废除项，如"拖-1 型""巡-3 型"）；
# 仅为警告：理论上可被"氦-3 型…"之类合法文本误伤，人工复核。
V1_MODEL_PATTERN = re.compile(r"[\u4e00-\u9fff]{1,3}-\d+\s*型")

ALLOWED_IDS = {"447-2", "447-2a", "447-4", "447-4a"}
ID_PATTERN = re.compile(r"447-\d+[a-z]?")


def detect_template(text: Path, path: Path, errors: list):
    m = TEMPLATE_PATTERN.search(text)
    if m:
        tpl = m.group(1).strip()
        if tpl not in TEMPLATES:
            errors.append(f"[结构] 未知模板声明：{tpl}（合法值：{TEMPLATE_NAMES}）")
            return None
        return tpl
    if EXEMPT_DEFAULT_DIR in path.parts:
        return "地点"
    errors.append(f"[结构] 缺模板声明行（模板：{TEMPLATE_NAMES} 之一）")
    return None


def validate_file(path: Path):
    errors, warnings = [], []
    text = path.read_text(encoding="utf-8")

    tpl = detect_template(text, path, errors)

    for meta in COMMON_META:
        if meta not in text:
            errors.append(f"[结构] 缺元数据项：{meta}")
    if tpl and tpl != "2200端":
        star_lines = [ln for ln in text.splitlines() if ln.startswith(STAR_LINE)]
        if not star_lines or len(star_lines[0].strip()) <= len(STAR_LINE):
            errors.append(f"[结构] 缺{STAR_LINE}行或为空")
    if tpl:
        for header in TEMPLATES[tpl]:
            if header not in text:
                errors.append(f"[结构][{tpl}] 缺字段标题：{header}**")
    if ACCEPT_NOTE not in text:
        errors.append("[结构] 缺尾部验收注释 <!-- 验收：… -->")

    for word in BLOCKLIST:
        if word in text:
            errors.append(f"[黑名单-阻断] 旧名词残留：{word}")
    for word in WARNLIST:
        n = text.count(word)
        if n:
            warnings.append(f"[黑名单-警告] 命中 {word} ×{n}（日常语义请人工复核，只报不改）")
    v1_hits = V1_MODEL_PATTERN.findall(text)
    for token in sorted(set(v1_hits)):
        warnings.append(
            f"[型号-警告] 疑似 v1 直译型号残留（人工复核）：{token} ×{v1_hits.count(token)}"
        )

    for uid in sorted(set(ID_PATTERN.findall(text))):
        if uid not in ALLOWED_IDS:
            allowed = "/".join(sorted(ALLOWED_IDS))
            errors.append(f"[白名单] 未登记天体目录号：{uid}（当前仅允许 {allowed}；新编号走待拍板登记）")

    return errors, warnings


def main() -> int:
    if len(sys.argv) > 2:
        print(__doc__)
        return 1
    root = Path(__file__).resolve().parent.parent
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "bible" / "worldbook" / "system-447"
    if not target.is_dir():
        print(f"FAIL：目录不存在 {target}")
        return 1
    files = sorted(target.glob("*.md"))
    if not files:
        print(f"FAIL：目录内没有 .md 条目 {target}")
        return 1

    total_err = total_warn = 0
    print(f"== validate-worldbook @ {target}（{len(files)} 条）==")
    for f in files:
        errors, warnings = validate_file(f)
        total_err += len(errors)
        total_warn += len(warnings)
        print(f"[{'PASS' if not errors else 'FAIL'}] {f.name}")
        for msg in errors + warnings:
            print(f"    {msg}")

    print(f"-- 合计：{len(files)} 条｜阻断错误 {total_err}｜警告 {total_warn}")
    if total_err:
        print("RESULT: FAIL —— 回改条目后重跑，禁止绕过")
        return 1
    print("RESULT: ALL GREEN")
    return 0


if __name__ == "__main__":
    sys.exit(main())
