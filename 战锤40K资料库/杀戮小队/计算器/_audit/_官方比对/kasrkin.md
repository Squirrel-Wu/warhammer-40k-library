# 官方逐字比对：kasrkin（卡舍津）

- 比对日：2026-12-28。只读比对。产物＝本记录；覆盖层无新增（数据集与官方现行正文逐字一致）。
- 官方存档：`计算器/kt_data/official/kasrkin.txt`（index_upd 29/04/2026；PDF 16 页；RAW=行 6-732，LAYOUT=行 733-1376）。自带 UPDATE LOG＋ERRATA APRIL ’26＋PREVIOUS ERRATAS（行 458-567），无问答节。
- 数据集：`计算器/kt_data/teams/kasrkin.json`（merge_data/1；site＋wahapedia 两源均 2026-12-28）。
- 方法：`_scratch/official_cmp_1/cmp.py`（归一空白/弯直引号/连字符后全文子串匹配＋按段匹配＋官方残余段覆盖分析）、`occ.py`（区分卡片页与勘误区出现位置）、`abcheck.py`（行动/能力名与 AP）；武器面板按 LAYOUT 逐特工解析后与数据集逐件逐档对照；任务点 Skill at Arms（战略诡计、四选项）专核。

## 一、比对条目数
特工 8（双向，含关键词 8 组）｜武器面板 31 行全量｜属性 8×4=32 项＋底座 8 项｜特工行动 4 条（TACTICAL COMMAND 0AP、MEDIKIT 0AP、AUSPEX SCAN 1AP、BATTLE COMMS 1AP）＋特工能力 9 条｜阵营规则 2（Skill at Arms 含四选项＋Rapid Fire）｜战略计谋 4＋交火计谋 4＋阵营装备 4（含 Combat dagger 武器表）｜指示物 6｜文本条目 55（逐字归一比对）。

## 二、武器面板小计（全量）
一致 31／不一致 0／官方有数据集无 0／数据集有官方无 0。属性 32 项＋底座（⌀28mm×8）全一致；关键词 8 组全一致。

## 三、实质不一致（覆盖层处理）
无。Skill at Arms 为战略诡计（"STRATEGIC GAMBIT … until the Ready step of the next Strategy phase"，官方行 211-213），数据集逐字一致；四选项 Light ’Em Up／Strike Fast／Ice In Your Veins／For Cadia! 完整（官方行 219-303），文本逐字一致（含 For Cadia! 的追加密伤句，行 268-270）。

## 四、措辞差异／待定记录（官方 PDF 内部：卡片正文 vs 勘误引文）
1. LONG-RANGE SCOPE：卡片（行 403-406）＝数据集。PREVIOUS ERRATAS（行 557-563）引文多出 "in the Roll Attack Dice step, if you retain any critical successes" 与 "(excluding hot-shot laspistol)"。两转录源与卡片一致 → 以卡片（现行正文）为准，记待定。
2. ELIMINATION PATTERN：卡片（行 343-344）无 "either"；勘误引文（行 536-538）与数据集有 "either"（"against an operative that either cannot retain any cover saves or is being scanned"）。数据集＝勘误引文，语义与卡片等价 → 记录，不覆盖。
3. COVER RETREAT：卡片（行 355-357）＝数据集（无 "ready"）；勘误引文（行 545-546）作 "another ready friendly KASRKIN operative"。待定。
4. MEDIC!：卡片（行 65）"can immediately perform"；勘误引文（行 504-505）"can then immediately perform"。数据集＝卡片（与既有项目裁定先例一致：正文为准）。
5. AUSPEX SCAN 卡片正文句末无句号（RAW 行 97、LAYOUT 行 874 均作 "cannot be obscured" 无"."），勘误引文（行 487）有句号。数据集与卡片逐字一致（含无句号），纯排版。

## 五、问答
官方无 RULES COMMENTARY / DESIGNER’S COMMENTARY 问答；faq 保持空。

## 六、结论
比对条目数 55｜数值不一致 0｜名单缺失 0｜文本滞后 0｜措辞差异 5（均为官方 PDF 卡片与勘误引文内部差异，数据集与其中一方逐字一致，未动覆盖层）
