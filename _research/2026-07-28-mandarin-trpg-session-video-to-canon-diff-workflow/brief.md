---
id: 2026-07-28-mandarin-trpg-session-video-to-canon-diff-workflow
topic: Mandarin TRPG session video to canon diff workflow
task_type: discover
status: decided
visibility: public-sanitized
created: 2026-07-28
---

# Mandarin TRPG session video to canon diff workflow

## Research question

最近30天有哪些真实 GM 工作流能把普通话跑团视频转成可追溯的战役状态差异、官方模组冲突和下次备团输入，并满足本地优先、半天内配置和人工审批？

## Decision goal

选择一个主方案与轻量/重度备选，形成可复制 SOP 和结构接口，并用一次真实会话验证。

## Scope and completion criteria

- 最近 30 天窗口固定为 2026-06-28 至 2026-07-28。
- 用 Last30Days 分别检索转录、战役状态、官方 lore、同意/隐私四组问题。
- 重点覆盖 r/DMAcademy、r/DnDBehindTheScreen、r/DnD、r/rpg 和 YouTube；相邻社区只补充直接经验。
- 把真人实际使用、开发者/产品宣传、反对意见/失败复盘分开记录。
- 主方案必须满足 Windows、本地普通话转录、Markdown/JSON、时间戳/来源、pending 审核、半天配置。
- 骰子、库存、HP、法术位和规则合法性不得由自由生成模型维护。
- 读取现有官方模组 PDF 和战役笔记只为建立接口与专名基线，不写回正式 Obsidian。
- 用第一次会视频抽查 15 分钟并执行完整状态闭环；若输入不存在，必须明确阻塞，不得模拟通过。

## Search method

先用 AnySearch 做公共发现，再以 Last30Days 3.16.0 跑四组严格 30 天检索。X 使用已登录 Firefox cookie 的 bird 路径，Reddit 使用公共组合检索，YouTube 使用 yt-dlp，并用公开网页和平台定向检索补充。旧材料仅用于解释失败机制、产品结构或工具安装要求。
