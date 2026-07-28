---
status: decided
outcome: Reference
live_verified: false
promotion_status: not_requested
approved_by:
approved_at:
---

# Decision

## Evidence summary

推荐把本地 `faster-whisper` 作为主转录层，把 WhisperX/pyannote 作为有条件启用的说话人层，再用固定 JSONL 接口生成 `session_event` 与 `canon_diff` 候选。渲染器只生成审核队列、双轨 recap 和下一次备团一页输入，拒绝直接写入 Obsidian vault。

这不是对某个专用 AI 产品的推荐。最近 30 天最可靠的真人经验只支持“录音/转录降低会中记笔记压力”和“Obsidian 适合本地链接及 PDF 页引用”；同一批经验也报告说话人标注麻烦、plot threads 仍会漏、复杂插件会反噬维护时间。专用产品的近期证据主要来自开发者账号、厂商短演示或内容营销，不能成为主方案。

研究结果为 `Reference`，不是 `Adopt` 或完整 `Trial`：本地工具链已装好并通过机械测试，但第一次会视频未找到，战役级验收没有运行。

## 推荐栈

### 主方案：本地候选 diff

1. PyAV 从视频抽取 16 kHz 单声道 WAV。
2. `faster-whisper small`、CPU int8、普通话、VAD、词级时间戳和专名提示。
3. 如参与者准确率未达 90%，再启用 WhisperX/pyannote 聚类；人工把 `SPEAKER_00` 映射为玩家/角色。
4. 模型只输出候选 `session_event`。
5. 将事件与上次已批准状态、官方来源比较，输出 pending `canon_diff`。
6. 人工批准后才允许另行更新正式 canon；本轮不执行写回。

### 轻量备选

会中只记新名字、关键决定和时间戳；玩家轮值十条 recap；会后按时间戳抽听。适合多人聚类失败、四小时音频处理过慢或玩家不同意 AI 处理时。它牺牲全量可搜索转录，换取最低维护成本和最清晰的同意边界。

### 重度备选

WhisperX/pyannote + 本地实体检索 + 版本化状态 ledger。只适合有 GPU、愿意维护 Hugging Face 模型许可、且长期战役足以抵消维护成本的情况。仍然不得取消人工审批。

## SOP

`视频 → 本地抽取音频 → 普通话转录 → 可选说话人聚类 → 专名词表纠错 → session_event → canon_diff → 官方来源冲突检查 → pending 审核队列 → 下一次备团包`

Canon 优先级为：桌上已发生事实 > GM 明示扩写/override > 指定版本官方材料 > 第三方 > AI 建议。玩家行动与模组冲突时，桌上事实继续生效，差异标记为 `diverges`，保留官方基线而不静默回滚。

## 真人经验、宣传与反对意见

- 真人实际使用：手机或在线会议录音、会后转录、人工整理成叙事；Whisper 能处理长录音但说话人配置麻烦；Obsidian 最稳定的价值是 session log、实体链接和 PDF 页链接。
- 产品/开发者宣传：自动 recap、Discord bot、直接导出 Obsidian、自动连线和“永不遗忘”。近期可核材料没有独立普通话长会测试。
- 反对与失败：未征得录音同意、把 AI 内容放入共享 wiki、自动补写事实、复杂 Obsidian 插件维护、plot thread 仍需人追踪。反对者也把手写 recap 和世界构建视为游戏本身，而非待消除的工作。

## 官方设定准确性

`official_source` 必须含版本、书名和页码或 URL。本地《溟渊的呼唤》中文版 PDF 为 226 页，物理第 18 页/印刷第 17 页是译名指南，已抽取少量专名到模板。任何找不到明确定位符的 lore 断言必须为 `unknown`；模型记忆不是来源。

骰子、HP、法术位、库存和规则合法性不进入自由生成层，继续以 VTT、角色卡或确定性记录为准。

## Counter-evidence and open questions

- X 登录检索可用，但四组结果被普通开团、实况和推广噪声淹没，未找到可核实的具体 GM 闭环。
- 严格 30 天 YouTube 检索只补到一条厂商短演示；旧视频可说明产品形态，不能证明效果。
- r/DnDBehindTheScreen 在窗口内提供了高质量 NPC 行为设计，但没有同等强度的 AI 状态闭环实测。
- typed canon ledger 的具体接口部分借鉴窗口外厂商材料；因此只采纳结构，不采纳“不会幻觉”等效果承诺。
- 第一次会视频缺失，参与者 90%、专名 95%、人工审核 45 分钟和泄密检查均未测。
- WhisperX 的本地说话人步骤需要 Hugging Face token/协议；无 GPU 的处理时间也未测。

## Mechanical verification

- Windows Python 3.12 虚拟环境创建成功。
- 安装 `faster-whisper 1.2.1`、`jsonschema 4.26.0`。
- `faster-whisper-small` 在 i7-12700 CPU/int8 上成功加载。
- 用 9 秒本地非跑团视频验证视频音轨抽取为 16 kHz 单声道 WAV，并跑通转录命令。
- schema、跨引用、官方来源、批准者字段和双轨可见性验证通过模板 smoke test。
- 渲染出审核队列、GM-private recap、player-safe recap 和下一次备团一页输入。
- 验证输出指向 Obsidian vault 时以退出码 1 拒绝写入。

## Semantic acceptance

已复读最终结论并抽查近期 r/rpg、r/dndnext、r/DungeonMasters、r/DMAcademy、r/DnDBehindTheScreen 及反对 AI 的 campaign wiki 讨论。结论没有把厂商宣传提升为产品采用证据。对官方 PDF 只读核查了页数、目录、世界概览和译名指南页面，并以视觉渲染确认专名表，不保存大段受版权保护内容。

语义验收只覆盖方案与机械实现；真实会话验收未完成。

## Pilot

`local-tools/gm-canon-loop/pilot-report.md` 记录了完整阻塞信息。当前结论是“工具链可进入试跑，不能决定回填第二次会”。提供第一次会视频的本地绝对路径后，才可继续 15 分钟金标准抽查和完整一次会报告。

## Recheck conditions

- 第一次会视频路径可用时，立即执行真实试跑。
- 说话人准确率低于 90% 时，比较人工时间戳轻量方案与 WhisperX 重度方案。
- 专名词表后仍低于 95% 时，扩大 campaign-private 词表或改用 medium 模型。
- 完整会话人工审核超过 45 分钟时，缩小事件类型或切换轻量方案。
- 出现独立的普通话长会、页码引用、canon diff 和泄密测试时，重新评估专用产品。
