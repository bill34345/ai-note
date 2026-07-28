# GM 战役状态闭环

把普通话跑团录像转成“候选事实”，而不是直接把模型输出当作 canon。

## 推荐主栈

- 转录：`faster-whisper`，Windows/CPU 使用 `small` 或 `medium`、`int8`、`language=zh`、VAD 和词级时间戳。
- 说话人：首轮先保留 `UNKNOWN`；需要多人区分时使用 WhisperX + pyannote 做本地聚类，再由 GM 把 `SPEAKER_00` 映射为角色或玩家。WhisperX 需要 Hugging Face 只读令牌并接受模型协议，因此不是无条件默认步骤。
- 状态提取：将转录分块交给任意模型，但只允许输出 `session_event` 和 `canon_diff` 候选 JSONL。
- 事实源：指定版本的官方 PDF、GM 明示 override、既有战役笔记。模型参数记忆不是来源。
- 写入：本工具只在独立工作目录生成审核队列、recap 草稿和下一次备团包；发现目标目录属于 Obsidian vault 时会拒绝写入。

## 为什么不是“全自动”

近期 GM 经验反复出现三种故障：长录音被截断或只处理末段、多人和专名混淆、自动摘要把误听升级成事实。产品演示普遍缺少独立的长战役准确率证据。因此主流程把自动化截止在 `review_status=pending`。

## 首次配置

PowerShell：

```powershell
cd local-tools/gm-canon-loop
.\setup.ps1
```

基础转录环境不会下载 Whisper 模型。第一次执行转录时才会下载所选模型。

## 单次会流程

1. 新建不在 Obsidian vault 内的私有工作目录。
2. 将录像路径和玩家同意状态写入私有 `session-manifest.json`。
3. 使用专名词表进行本地转录：

```powershell
.\.venv\Scripts\python.exe .\scripts\transcribe.py `
  --input "D:\private\session-01.mp4" `
  --output "D:\private\session-01\transcript.jsonl" `
  --glossary ".\glossary.example.tsv" `
  --model small `
  --language zh
```

4. 若需要说话人聚类，按 `prompts.md` 中的 WhisperX 段执行；人工映射说话人标签。
5. 用 `prompts.md` 的“事实事件提取”提示词生成 `session-events.jsonl`。
6. 用“canon diff”提示词生成 `canon-diffs.jsonl`；全部保持 `pending`。
7. 放入 `official-sources.jsonl` 后验证并渲染：

```powershell
.\.venv\Scripts\python.exe .\scripts\validate_and_render.py `
  --official-sources "D:\private\session-01\official-sources.jsonl" `
  --events "D:\private\session-01\session-events.jsonl" `
  --diffs "D:\private\session-01\canon-diffs.jsonl" `
  --output-dir "D:\private\session-01\review"
```

## Canon 优先级

1. 已发生的桌上事实；
2. GM 明示扩写或 override；
3. 指定版本的官方材料；
4. 第三方资料；
5. AI 建议。

玩家行动与模组冲突时，保留桌上事实，同时把 `official_relation` 设为 `diverges`，记录“官方基线 → 当前偏离”。不得静默改回官方剧情。

## 文件接口

- `official_source`：见 `schemas/official-source.schema.json`
- `session_event`：见 `schemas/session-event.schema.json`
- `canon_diff`：见 `schemas/canon-diff.schema.json`

审核渲染器还执行以下硬规则：

- `canon_diff.evidence_event_ids` 必须引用已有事件；
- 非 `unknown` 的官方关系必须给出官方来源；
- `approved` 必须包含 `reviewed_by` 和 `reviewed_at`；
- 玩家版只包含 `visibility=player_safe`；
- 不允许直接向任意 Obsidian vault 写输出。

## 通过标准

使用 `evaluation-checklist.md` 抽查连续 15 分钟：

- 主要事件与参与者识别准确率至少 90%；
- 加入专名词表后专名正确率至少 95%；
- 官方 lore 断言必须有来源，否则为 `unknown`；
- 所有 canon 更新必须有时间戳事件或人工笔记证据；
- 人工纠错与审核不超过 45 分钟；
- 玩家版不得包含 `gm_private`。

任何一项失败都不允许回填正式笔记。先定位失败环节，再决定降级到轻量方案或升级到重度方案。

## 备选

- 轻量：录音 + 会中记关键时间戳 + 玩家轮值十条 recap。适合说话人聚类失败或四小时音频处理成本过高时。
- 重度：WhisperX/pyannote + 本地检索索引 + 实体级版本历史。适合有 GPU、愿意配置 Hugging Face 模型许可、且长期战役收益能抵消维护成本时。
