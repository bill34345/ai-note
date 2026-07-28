---
status: decided
outcome: Reference
live_verified: false
promotion_status: not_requested
approved_by:
approved_at:
---

# Decision

## Evidence-backed conclusion

把 AI 放在 GM 判断之外的辅助层，而不是放在规则、canon 或玩家选择之上。最近 30 天的真人经验支持五类有限用途：把已获同意的录音转成候选记录、从既有资料抽取当前状态、生成多个备选钩子和 NPC 反应、压缩会前上下文、在会后提出 canon 差异。证据不支持让通用聊天模型独立维护长期状态、裁定规则或仅凭参数记忆回答官方 lore。

研究结果适合作为 `Reference`：它给出可直接复用的工作流和风险控制，但没有证明某一产品值得采用，也没有足够独立数据把任何工具称为长期可靠的 canon 系统。

## Reusable workflow

1. **先定来源层级。** 桌上已经发生并经 GM 确认的事实最高；GM 明示的 homebrew override 次之；指定版本、版本号和世界设定的官方材料作为基线；第三方资料另层存放；模型记忆不构成来源。
2. **维护三个账本。** `canon/world rules` 保存不应随意改变的事实；`current state` 保存 NPC、阵营、地点、任务、物品和关系；`session diff` 只保存本次发生的新增、变化、死亡、转移和未决线索。
3. **会前只给窄上下文。** 输入上次 recap、当前场景、开放线索、相关 NPC 卡和必要的官方摘录。要求每个 lore/规则断言给出书名、版本、页码或实体 ID；找不到就输出 `unknown`，不得补写。
4. **让 AI 分歧式构思。** 一次要三种钩子、后果、NPC 反应或场景变化，并标注它们依据的既有动机。准备情境，不准备唯一结局。临时 NPC 保持 `provisional`，只有玩家持续关注后才晋升为 canon 重点。
5. **会中保持极简。** 只记新名字、关键决定、物品转移、死亡和待确认事实；骰子、先攻、HP、法术位、库存与规则合法性继续由 VTT、表格或确定性程序管理。
6. **会后采用候选更新队列。** 在全桌同意后录音和转录；AI 提取场景、事件、实体、库存变化、开放线索与低置信度项；GM 逐条批准后才写入 canon。保留原转录时间戳作为证据。
7. **输出双轨 recap。** 一份 GM-private 记录秘密、未决线索和下次行动；一份 player-safe 版本只含玩家已知事实。纠错和 retcon 必须作为显式 diff，而不是静默覆写历史。
8. **下次会前跑冲突检查。** 比较新提案与官方来源、table canon 和旧状态；列出冲突、缺少出处和低置信度项，由 GM 选择修正、retcon 或明确 homebrew override。

## Failure cases

- 模型在找不到 canon 时以同样自信的语气编造，且不会自动区分“已知”与“建议”。
- wiki 内的规范页可能没有被检索命中；同一实体分散到 NPC 表、关系表和知识图谱后，模型会取到不完整或过期版本。
- 手工同步多个资料库会把节省的备团时间重新消耗在数据维护上。
- 自治 AI GM 会漏掉规则和物理后果，长期库存、任务、NPC 目标及线索需要玩家反复提醒；目标还可能过度僵化。
- 自动转录会混淆说话人、专有名词和重叠语音；自动摘要可能把误听升级为 canon。
- AI 过度生成会造成 lore dump、过量 NPC 背景和难以在桌上扫读的长文。
- 录音、上传第三方服务和 AI 内容进入共享 wiki 可能违反玩家对隐私、原创性、参与感和署名的预期。

## Real experience, marketing, and opposition

- **真人经验：** 最一致的正面反馈是“少记会中、会后整理”“转录减轻注意力负担”“AI 生成随机表、名字、候选钩子和 recap 草稿”。最一致的限制是长期记忆、规则后果和线索追踪仍需人工接管。
- **产品宣传：** Grimoire 与 Tabletop Arc 的 typed entity、evidence、confidence、diff、visibility 和 GM approval 模式值得借鉴；但其效率数字、长期可靠性和“不会幻觉”均未被独立验证。YouTube 的近期结果也主要是提示词内容、产品评测和小样本实验。
- **反对意见：** 反对者不仅担心质量，还把写 recap、世界构建和玩家贡献视为游戏本身；另有原创性、训练数据、劳动影响和桌主规则的伦理争议。较折中的意见允许 AI 脑暴或无障碍辅助，但要求人类重写、公开边界和一致执行。

## Counter-evidence and coverage gaps

- r/DnDBehindTheScreen 在窗口内有高质量 NPC 设计讨论，但没有检索到同等强度的 AI 专题；r/DnD 的高互动信号主要是 `No AI` 原创标识。
- X 登录检索本身可用，但缩写碰撞和多语言噪声很高，没有得到可核实的 GM 工作流，未纳入结论权重。
- YouTube 找到四条窗口内相关视频，但三条关键视频的字幕抓取受 bot challenge 阻断；只能使用公开标题、日期、说明和可得评论。
- Agent Reach 的 Reddit OpenCLI 路径不可用，后续通过 Last30Days 和公开 Reddit 页面复核；GitHub 源返回 401，但 GitHub 并非本问题的关键证据面。
- 两篇关于结构化 canon 的详细材料均为窗口外厂商内容；它们只用于解释失败机制和设计模式。
- 没有发现任何近期、独立、长战役级测试能证明通用模型或专用产品对官方 D&D lore 保持稳定准确。

## Mechanical verification

`validate_research_pack.py` 已运行并通过；结构、证据 ID、状态、评分计算和公开安全检查均有效。

## Semantic acceptance

已复读最终结论，并抽样核对 r/rpg 会话记录、r/DMAcademy 备团与 lore、r/dndnext campaign wiki 争议、AI DM 失败案例及两篇厂商材料。反证改变了结论：产品的结构化记忆模式保留为参考，但没有升级为产品推荐或“解决幻觉”的事实。覆盖缺口、窗口外证据和平台阻断均已显式披露。

## Recheck conditions

- 出现可复现的 10 次以上长战役、跨 20 次会以上的官方 lore/连续性准确率测试。
- YouTube 字幕恢复可取，或能获得近期创作者的完整实战记录。
- r/DMAcademy、r/DnDBehindTheScreen、r/DnD、r/rpg 出现新的高互动 AI 实战复盘。
- 任一产品公开可审计的 source citation、版本隔离、冲突检测和人工审批评测。
- 需要对某个具体工具做产品级采用决策时，另开 `product` 或 `compare` 研究包。
