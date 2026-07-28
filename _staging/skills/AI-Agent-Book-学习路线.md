---
title: AI Agent Book 学习路线
category: skills
tags: [ai-agent, learning, practice, evaluation]
relationships:
  - target: "[[references/深入理解-AI-Agent-设计原理与工程实践]]"
    type: derived_from
  - target: "[[skills/Codex学习工作流]]"
    type: uses
  - target: "[[concepts/Agent-评估闭环]]"
    type: uses
sources:
  - "https://github.com/bojieli/ai-agent-book/blob/6f9132df8637df3c2350379d790ae9fc89dce3c9/docs/zh-CN/LEARNING.md"
  - "https://github.com/bojieli/ai-agent-book/tree/6f9132df8637df3c2350379d790ae9fc89dce3c9"
  - "_research/2026-07-28-bojieli-ai-agent-book/decision.md"
summary: 一条以问题、产物和证据为完成标准的八周学习路线；先做免费离线练习，再按需求进入 API、训练、多模态与多 Agent 扩展。
provenance: {extracted: 0.36, inferred: 0.61, ambiguous: 0.03}
base_confidence: 0.57
lifecycle: draft
lifecycle_changed: 2026-07-28
tier: core
created: 2026-07-28T09:35:00+08:00
updated: 2026-07-28T10:38:00+08:00
---

# AI Agent Book 学习路线

> [!goal]
> 目标不是“读完十章”，而是在八周内建立一套能用于自己项目的 Agent 设计与验证方法：会拆能力面、会画上下文与工具边界、会设计评估、会从失败轨迹提出最小且可回滚的改动。

## 开始前先写一张场景卡

用一个你真想做的 Agent 贯穿全程。控制在一页：

| 问题 | 你的答案 |
|---|---|
| 用户要完成什么？ |  |
| 哪些状态必须从环境读取？ |  |
| 哪些动作会改变外部状态？ |  |
| 最坏失败是什么？ |  |
| 什么证据才能证明任务完成？ |  |
| 单次可接受的时间、token 与费用？ |  |

没有现成项目时，可用“读取一个小型本地知识库，回答问题并给出来源”的只读 Agent。它能覆盖上下文、检索、工具和评估，又避免真实外部副作用。

## 八周路线

每周按 3–5 小时设计；如果时间更少，保持顺序，延长周期。

| 周 | 阅读 | 当周问题 | 必做产物 | 可选实验 |
|---|---|---|---|---|
| 1 | 导论、第 1 章 | 我的系统哪里需要自主性，哪里应该是固定程序？ | 三要素图、Harness 边界、五类失败清单 | `learning-from-experience` 的 Q-learning 离线路径，仅观察“经验如何形成”；不把它当 LLM 结论 |
| 2 | 第 2 章 | 每一步模型到底看见什么，哪些信息会过期或污染？ | 上下文清单、稳定/动态分层、压缩前后恢复测试 | `kv-cache --report` 读取已有样例离线复算；实时比较需要 API |
| 3 | 第 3 章 | 事实、用户偏好、任务状态分别该放哪里？ | 20 条小语料、5 个查询、召回/误召回表、删除与过期规则 | `sparse-embedding/cli.py` 的标准库离线 BM25 |
| 4 | 第 4–5 章 | 怎样让工具动作可理解、可审批、可验证？代码能把什么判断变确定？ | 一个只读工具契约 + 一个规则程序 + 反例测试 | `active-tool-discovery --offline`；`code-for-logic --mode solver` |
| 5 | 第 6 章 | 怎样证明新版本比基线好？ | 评估卡、10 个任务、失败分类、成本与延迟栏、保留行为 | `agent-cost-analysis --offline`，只复算已有轨迹 |
| 6 | 第 7–8 章 | 问题该修在知识、Skill、程序还是模型参数？ | 一条失败轨迹三层诊断、最小补丁、回归集和回滚条件 | `trajectory-verifier`；这是当前已在本机通过 3/3 单测的入口 |
| 7 | 第 9 章 | 实时和多模态会新增哪些状态与风险？ | 一张语音或 GUI 时序图，标出打断、确认、超时、恢复 | 首轮只做纸面设计；真实实验按 API/模型/浏览器条件另行审计 |
| 8 | 第 10 章 + 复盘 | 拆成多个 Agent 是否真的带来新信息？ | 单 Agent 基线、最小拆分、交接协议、重复工作统计、总复盘 | `staged-system-prompt --list-stages` 只读配置；完整演示需 API 且会在临时目录执行代码 |

## 离线练习梯度

以下是从固定提交 README 筛出的候选，不等于全部已运行：

1. **轨迹验证**：`chapter8/trajectory-verifier`。无需 API 的启发式 Judge；本机已实际执行 `python -m unittest -v test_verifier.py`，3/3 通过。重点是区分环境结果、过程规则、语言质量。
2. **BM25 检索**：`chapter3/sparse-embedding/cli.py`。推荐入口只用 Python 标准库，可在内置十篇语料上看 TF、IDF、BM25 贡献和 recall/precision/MRR。服务端与 SPLADE 是另一套依赖，不要混跑。
3. **成本复算**：`chapter6/agent-cost-analysis --offline`。从仓库录制的 `sample_trace.json` 重算价格与成本构成。它验证计算管线，不是你的模型实时成本。
4. **主动工具发现**：`chapter4/active-tool-discovery --offline`。token 与墙钟时间是真实机制测量，路由准确率来自脚本化 mock；只能学习注入结构，不能证明真实模型准确率。
5. **代码化逻辑**：`chapter5/code-for-logic --mode solver`。用 `python-constraint` 做确定性基线。它能证明形式化规则可验证，不能证明所有自然语言问题都适合转 CSP。
6. **阶段脚手架**：`chapter10/staged-system-prompt --list-stages`。只打印角色、提示、工具和转换条件。完整模式会调用模型并在临时目录执行生成代码，属于下一风险等级。

## 每次实验的安全门

在运行任何目录前，把下面八项写进实验记录。任一项答不上来，就先不运行：

- [ ] 锁定了提交与实验目录，不从浮动 `main` 直接执行。
- [ ] 读过 README、依赖、入口脚本和测试；知道会写哪些文件。
- [ ] 明确是否联网、下载模型、调用付费 API 或上传数据。
- [ ] 明确是否会执行 shell、浏览器、邮件、IM、数据库或外部系统动作。
- [ ] 当前 Windows、Python、CPU/GPU 条件匹配；不把仓库“✅”当兼容性证明。
- [ ] 使用隔离环境与非敏感测试数据，凭证不写入 Wiki 或日志。
- [ ] 有基线、固定输入、成功条件和失败条件。
- [ ] 有清理、取消和回滚方式。

## 每章的学习记录模板

```markdown
## 第 N 章：主题

- 我原来要解决的问题：
- 本章最重要的一个判断：
- 它改变了哪项设计：
- 反例或不适用条件：

### 练习
- 固定提交与目录：
- 运行环境：
- 基线：
- 改动：
- 观察指标：
- 实际结果：
- 失败与副作用：
- 结论强度：已验证 / 仅源码推断 / 仍未知

### 下一步
- 要补的证据：
- 是否更新 Wiki：
```

## 综合作业：从失败到可回滚改进

完成第 6 周后，用自己的场景跑一次完整闭环：

1. 固定 10 个任务和当前版本，保存轨迹。
2. 只选一个重复失败类型，不同时改多处。
3. 判断根因位于模型、上下文、工具还是 Harness。
4. 选择最小载体：知识、Prompt/Skill、程序或参数。
5. 在训练集外准备边界集与保留集。
6. 实施一个可逆改动，比较任务成功、成本、延迟和新增回归。
7. 明确接受、继续观察或回滚，并记录证据。

这份作业通过的标准不是“指标涨了”，而是别人能依据你的记录复现判断，并能解释为什么不是随机波动或评估泄漏。对应方法见 [[concepts/Agent-评估闭环]] 与 [[concepts/模型后训练与-Agent-持续进化]]。

## 何时可以跳章

- 只做文本/工具 Agent：第 9 章可后置。
- 没有训练资源或明确评估信号：第 7 章只读概念，不跑训练。
- 单 Agent 尚未建立基线：不要用第 10 章的多 Agent 结构掩盖单体问题。
- 时间只够两周：读 1、2、4、6、8 章，完成三要素图、工具契约、评估卡和失败轨迹诊断。

## 学习验收

- [ ] 能用模型/上下文/工具/Harness 定位至少三类真实失败。
- [ ] 能解释 Skill、工具、记忆和上下文的边界。
- [ ] 能给一个外部副作用设计审批与结果验证。
- [ ] 能设计包含保留行为和成本的评估，而不是只看单一分数。
- [ ] 能说明为什么某次改进应该写进知识、Skill、程序或模型参数。
- [ ] 能为多模态或多 Agent 方案给出单体基线与新增价值。
- [ ] 至少完成一个离线实验，并准确标注“它证明了什么、没证明什么”。

## 关联页面

- 书籍与逐章入口：[[references/深入理解-AI-Agent-设计原理与工程实践]]
- 九张概念卡从 [[concepts/Agent-系统三要素与-Harness]] 开始
- 研究证据进入 Wiki 的方法：[[skills/Codex学习工作流]]
