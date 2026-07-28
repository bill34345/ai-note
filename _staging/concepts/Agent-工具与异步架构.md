---
title: Agent 工具与异步架构
category: concepts
tags: [ai-agent, tools, mcp, async, safety]
relationships:
  - target: "[[concepts/Agent-系统三要素与-Harness]]"
    type: extends
  - target: "[[concepts/Coding-Agent-与代码元能力]]"
    type: related_to
  - target: "[[concepts/多-Agent-协作设计]]"
    type: related_to
sources:
  - "https://github.com/bojieli/ai-agent-book/blob/6f9132df8637df3c2350379d790ae9fc89dce3c9/book/chapter4.md"
summary: 将工具设计为有真实语义、最小权限、可验证结果和可中断生命周期的动作协议，并用主动发现控制大工具集的上下文成本。
provenance: {extracted: 0.76, inferred: 0.22, ambiguous: 0.02}
base_confidence: 0.57
lifecycle: draft
lifecycle_changed: 2026-07-28
tier: core
created: 2026-07-28T09:35:00+08:00
updated: 2026-07-28T10:38:00+08:00
---

# Agent 工具与异步架构

工具是模型与环境之间的动作协议。好工具不只“能调用”，还要让模型正确理解动作，让系统限制权限，让验证器读取真实结果。

## 五类工具与不同风险

| 类型 | 例子 | 首要设计问题 |
|---|---|---|
| 感知 | 搜索、读文件、查询数据库、读取页面 | 分页、截断、来源、时效、未命中语义 |
| 执行 | 写文件、发消息、改订单、运行代码 | 权限、审批、幂等、沙箱、回滚 |
| 协作 | 子 Agent、人工介入、产物交接 | 生命周期、身份、共享状态、完成协议 |
| 事件触发 | Webhook、定时器、邮件、GitHub 事件 | 去重、优先级、重放、来源认证 |
| 用户沟通 | 追问、通知、异步回执 | 渠道、身份、隐私、响应期限 |

把它们都抽象成普通函数会隐藏关键差异：读文件失败可以重试，发送支付指令失败却可能已产生部分副作用。

## 工具契约

一个可用的工具定义至少回答：

- **何时用**：适用条件与不适用条件。
- **输入是什么**：字段、类型、单位、默认值、枚举和相互约束。
- **会发生什么**：读、写、网络、费用、权限域。
- **返回什么**：成功、未命中、部分成功、可重试错误和永久错误。
- **怎样证明成功**：结果 ID、状态读取、断言或外部回执。
- **怎样恢复**：取消、补偿、回滚或转人工。

模型看到的 schema、调用层转换后的参数和外部系统实际语义必须一致。否则 Agent 可能“正确调用了错误动作”。

## MCP 解决互操作，不解决信任

MCP 能统一工具发现和调用接口，但不会自动保证服务器可信、描述准确或权限合理。接入一个 MCP server 等于新增一条代码、网络、凭证和数据边界，仍需审查：

- 工具列表与动态变化；
- 服务器运行位置和网络出口；
- 凭证可见范围；
- 返回内容是否可能携带提示注入；
- 哪些调用必须人工批准。

## 主动工具发现

当工具达到几十或上百个，全量注入会消耗上下文并增加错选。可只暴露少量基础工具和 `discover_tools`，让 Agent 按当前子任务检索工具 schema。

书中 `active-tool-discovery --offline` 能展示“全量注入、一次预筛、按需发现”的 token 与检索结构。离线准确率由脚本化 mock 路由产生，不能作为真实模型准确率证据；其耐久价值是揭示：工具发现应随实际子任务发生，而不是只在初始查询上筛一次。

## 异步状态机

长任务需要明确状态，而不是让一个模型调用一直等：

```mermaid
stateDiagram-v2
    [*] --> queued
    queued --> running
    running --> waiting_external
    waiting_external --> running
    running --> waiting_user
    waiting_user --> running
    running --> succeeded
    running --> failed
    queued --> cancelled
    running --> cancelled
    failed --> retrying
    retrying --> running
```

每个任务需要稳定 ID、优先级、截止时间、取消信号、重试策略和可查询进度。新事件到来时要明确：排队、打断当前任务、并行，还是合并。副作用工具还需要幂等键，避免恢复或重放造成重复动作。

## 设计判断

- 先做窄而清晰的工具，不要让一个“万能执行”接口绕过权限。
- 读与写分离；计划与提交分离；可逆与不可逆分离。
- 结果协议保留结构化错误，不把所有失败压成一段自然语言。
- 默认从只读工具学习，再逐级开放可逆写入和不可逆动作。
- 异步系统中，模型不能拥有任务状态的唯一副本；状态必须外置。

## 常见失败模式

- schema 省略单位、默认值或危险字段，真实调用层静默补齐。
- 工具返回“请求已接收”，Agent 却当成最终成功。
- 超时后原样重试，导致重复发送、重复下单。
- 大量工具全量注入，模型在相似名称中错选。
- MCP 服务器接入后沿用 Agent 的全部凭证。
- 用户取消只停止前端显示，后台任务仍继续产生副作用。

## 实践：为一个写工具做威胁建模

选一个“写文件”或“发消息”工具，写出正常、未命中、权限拒绝、部分成功、超时但已执行、重复请求六种返回。再为每种情况定义 Agent 下一步和人工审批点。这个练习比新增更多工具更能提升系统可靠性。

## Open Questions

- 工具描述变化时，如何保证缓存、评估任务和权限策略同步更新？
- 哪些异步事件可以自动打断，哪些必须等到安全检查点？
- 主动发现节省的 token 是否抵消了额外检索步骤和漏召回风险？

## Related

- 总体控制：[[concepts/Agent-系统三要素与-Harness]]
- 代码工具：[[concepts/Coding-Agent-与代码元能力]]
- 协作生命周期：[[concepts/多-Agent-协作设计]]
- 来源：[[references/深入理解-AI-Agent-设计原理与工程实践]]
