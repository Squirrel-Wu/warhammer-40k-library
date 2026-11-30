# 泔水工厂 novel-factory

个人娱乐项目：AI 辅助网文量产流水线。产出仅供自娱，不对外发布。

## 内容尺度

成熟分级：阴暗题材（风月/赌/毒/暴力/剥削）允许作为世界事实与叙事承重元素存在。三把尺：镜头对准事实与后果、不对准行为体验与感官细节；以代价与余波呈现、不美化任何回报；不承重的场景删掉。绝对禁区：色情/擦边感官细节、成瘾快感体验化、暴力过程工笔化。触线时降级续写并标记，禁止无后文中断。完整规范与触线处置协议见 `AGENTS.md`。产出仅供自娱、不对外发布。

## 流水线说明

题材定位 → 总大纲 → 卷纲 → 章纲（细纲）→ 正文生成 → deslop 自检 → 归档

每个环节的产物落盘到对应目录，不依赖聊天记录：

| 环节 | 产物 | 落盘位置 |
| --- | --- | --- |
| 题材定位 | 题材/风格决策 | `state/tracking.json` 的 genre 等字段 |
| 总大纲 | 全书大纲 | `outline/` |
| 卷纲 | 每卷粗纲 | `outline/volume-XX.md` |
| 章纲（细纲） | 章节细纲 | 各卷纲文件内 |
| 正文生成 | 章节正文 | `chapters/`（每章一个文件） |
| deslop 自检 | 按 `lint/deslop-rules.md` 逐条检查并修订 | 修订结果直接更新 `chapters/` 内正文 |
| 归档 | 状态更新 | `state/tracking.json` + bible 各表 |

## 项目树

```
novel-factory/
├── AGENTS.md               ← 宪法：规范+决策日志(v1~v6)+主会话操作手册
├── HANDOFF-启动提示词.md    ← 新窗口开工用，粘贴即用
├── PLAN.md                 ← 路线图+各版次变更日志
├── README.md
├── outline/                ← master.md 总大纲 + volume-01.md 卷纲
├── bible/
│   ├── world.md            ← 世界观总览（指针页）
│   ├── military-systems.md ← 舰船八级/武器对策/单兵/天花板铁则
│   ├── naming-styleguide.md← 命名标准+新旧对照 102 行
│   ├── characters.md / timeline-truth.md / timeline-reader.md / foreshadow.md
│   └── worldbook/
│       ├── worldbook-standard.md ← 世界书模板+宇宙生成原则+人物卡框架
│       └── galaxy-map.md   ← 河系地理+7 条要道+舞台星系 21 条
├── research/               ← 三份调研档案
├── lint/deslop-rules.md    ← 去AI味家规
├── tools/gen-star-registry.py ← 星表生成（seed 固定+断言校验）
├── state/
│   ├── tracking.json       ← 全局状态底账
│   └── star-registry.json  ← 1700 星系底噪星表
└── chapters/               ← 正文（待写）
```

## 审阅指南（想快速掌握项目，按此顺序读）

1. `AGENTS.md` 决策日志 —— 全部已拍板决策的完整记录
2. `outline/master.md` —— 这本书是什么、七卷怎么走
3. `bible/worldbook/galaxy-map.md` —— 舞台在哪、势力在哪
4. `bible/military-systems.md` —— 打起来是什么样
5. `PLAN.md` —— 干到哪了、接下来干什么

## 协作模式

主会话统筹分派，子 agent 执行。所有状态以 `state/tracking.json` 和各 md 文件为准，跨会话可续：新会话先读 `README.md` → `PLAN.md` → `state/tracking.json` → 相关 bible/outline 文件，即可接续工作。

## 双时间线机制

- `bible/timeline-truth.md` — **作者真相**：上帝视角全部事实，含尚未披露的底牌。
- `bible/timeline-reader.md` — **读者已知**：正文实际披露到哪，读者视角的进度。
- 伏笔在 `bible/foreshadow.md` 登记，字段包括：埋设章节 / 伏笔内容 / 预计回收章节 / 状态。

写作时两线对照使用：防止"作者知道但读者不知道的信息"提前泄露，以及伏笔埋了忘收。
