---
title: AI Agent Book
category: entities
tags: [ai-agent, book, open-source, learning]
aliases: [深入理解 AI Agent, ai-agent-book, AI Agents in Depth]
relationships:
  - target: "[[references/深入理解-AI-Agent-设计原理与工程实践]]"
    type: related_to
  - target: "[[skills/AI-Agent-Book-学习路线]]"
    type: related_to
sources:
  - "https://github.com/bojieli/ai-agent-book/tree/6f9132df8637df3c2350379d790ae9fc89dce3c9"
  - "https://github.com/bojieli/ai-agent-book/blob/6f9132df8637df3c2350379d790ae9fc89dce3c9/LICENSE"
  - "_research/2026-07-28-bojieli-ai-agent-book/decision.md"
summary: 李博杰维护的开源 AI Agent 教材与章节实验仓库；本 Wiki 将其作为持续更新的学习来源，而非已整体验收的软件产品。
provenance: {extracted: 0.83, inferred: 0.12, ambiguous: 0.05}
base_confidence: 0.57
lifecycle: draft
lifecycle_changed: 2026-07-28
tier: supporting
created: 2026-07-28T09:35:00+08:00
updated: 2026-07-28T10:38:00+08:00
---

# AI Agent Book

## 实体卡片

| 字段 | 内容 |
|---|---|
| 项目 | `bojieli/ai-agent-book` |
| 中文书名 | 《深入理解 AI Agent：设计原理与工程实践》 |
| 英文名 | *AI Agents in Depth* |
| 作者/主要维护者 | 李博杰（GitHub：`bojieli`） |
| 形态 | Markdown 书稿、在线文档、多语言版本、按章实验目录 |
| 许可证 | Apache-2.0 |
| 本 Wiki 锚定版本 | `6f9132df8637df3c2350379d790ae9fc89dce3c9`（2026-07-27） |
| Wiki 决策 | `Reference`：值得系统学习，不代表整仓实验已采用或验证 |

## 它在 Wiki 里承担什么角色

这个实体页只回答“它是什么、哪个版本、现在如何使用”。详细的书籍论点和逐章入口在 [[references/深入理解-AI-Agent-设计原理与工程实践|书籍来源页]]；真正开始学习时走 [[skills/AI-Agent-Book-学习路线|学习路线]]；为什么允许进入 Wiki、哪些证据仍不足，则看 [[_research/2026-07-28-bojieli-ai-agent-book/decision|研究决策]]。

该项目的长期价值不在某个特定模型或 API 示例，而在一条完整的 Agent 工程主线：

> 模型、上下文、工具决定能力面；Harness、评估信号与发布回滚决定这些能力能否可靠进入真实系统。

## 当前维护与兼容性判断

- 审计快照显示仓库仍在活跃更新，正文和实验也会一起修订。
- 章节目录不是单一 Python 包：实验各自携带依赖、配置和外部集成，不能用一个安装结论覆盖全仓。
- “✅ 可独立运行”只表示代码放在本仓库，不等于无需凭证、无需下载模型、兼容原生 Windows，或已经通过本机验证。
- 本 Wiki 因而固定提交链接；将来原仓变化时，应新建研究快照并比较差异，不静默覆盖现有结论。

## 已知验证边界

目前只有 `chapter8/trajectory-verifier` 的离线单元测试在本机 Windows 上实跑并通过 3/3。其他实验在学习路线中只按源码和 README 分为“离线候选”“需要 API”“高成本扩展”，尚未运行的不会写成已验证。

## 入口

- [固定提交](https://github.com/bojieli/ai-agent-book/tree/6f9132df8637df3c2350379d790ae9fc89dce3c9)
- [[references/深入理解-AI-Agent-设计原理与工程实践|书籍来源与逐章导读]]
- [[skills/AI-Agent-Book-学习路线|按产物推进的学习路线]]
- [[skills/Codex学习工作流|本 Wiki 的研究—学习—晋升工作流]]
