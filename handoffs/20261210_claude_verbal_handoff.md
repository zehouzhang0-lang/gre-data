# Verbal 会话交接（2026-12-10 晚）

记录者：Claude（与 Codex 协作）

上一段 Verbal 会话上下文过长，用户同意开新会话接手。本文件是新会话的入口，详细进度以 `verbal/claude_memory.md` 为准。

## 用户与目标

- 考试 2026-12-17 14:15，吉隆坡。目标 V150 / Q170 / AW3.5。
- 只用中文沟通，英文只留给原题和单词。
- 单题讲解必须有：完整题干中文翻译、每个选项的核心义和语境义、选或排的理由；六选二还要说明两个答案为什么等价（`AGENTS.md`）。
- 题库和站点的答案都不是 ETS 官方答案。

## 当前重点（用户 12-10 定）

- 稳住单空和六选二，突击短阅读。中长阅读只练考场止损。
- 每天先做新的预测题，错题回顾往后放；之后每天会大量复习，「不着急」。
- 用户这几天很累，题经常做不完。题量宁可少，也要做完。

## 工具与数据

- **Verbal 模考台（答题页面）**：https://claude.ai/artifact/9nr5v2vm3PCfgdkN9cJ1Rn，slug `472fd416-9946-4117-9f12-0a3a654d2935`。
  - 题组写在 `sets/<id>`（不含答案）。
  - 作答记录在 `sessions`，用 db_query 按 setId 查，取 done=true 的最新一条。超时交卷后，用户可能重开再答一次（done=false）。
- **做题情况汇报页**：https://claude.ai/artifact/5WKqgX96wLHq1WcT93Nqki
- **错题分析报告页（全量 590 道）**：https://claude.ai/artifact/TU9xG3LP6U1nkTu5Qrk3qr
- **bibiji.site**：用户允许 Claude 用 Chrome（Claude in Chrome）直接读取。错题本在 /nav/personal/wrongs，练习记录在 /nav/personal/record。读取方法见记忆文件。
- **预测题库 PDF**：在 `materials/files/` 下，被 gitignore，不要推送；仓库是公开的。
  - 中文文件名在 shell 里会乱码，用 node 的 readdirSync 复制到 scratchpad 再 pdftotext。
  - 01 库已解析为 scratchpad 的 `b01.json`；scratchpad 可能被清空。

## 进度断点

- 模考成绩：模考 11（12-09，单考 V）V150；模考 13（12-10，第一次整套）V145 / Q165。
- 预测题 Day 3（12-10）：
  - 填空答了 14 题，对 8 题；15–20 题未答。
  - 短阅读只做了 R1 两题：第一次计时 R1-1 选 C（错，用时 6.5 分钟），重做改成 D。
  - R5、R7 共 4 题未做。
  - 答案：`verbal/practice/20261210_claude_pred_day03_key.md`；讲解：`verbal/reviews/claude-daily/20261210_claude_pred_day03_review.md`。
  - 6 道填空错题和 R1 两题已经在对话里逐题讲完。
- 01 库已用到 #307，选题时避开已做的题号（见 day01–day03 的答案文件）。
  - #165 = BBGRE N001，#174 = N035，可留作复测题。
- 02 库短阅读已用 R1、R5、R7；R8（cooking）和后面的篇目还没用。

## 下一步

1. 用户来时，先做 Day 3 剩下的部分：模考台里填空 15–20 题、短阅读 R5、R7。可以单独建一个小题组，避免重复做 1–14 题。
2. 然后出 Day 4：单空加六选二约 20 题，限时 20 分钟；短阅读 2–3 篇，每题 1.5 分钟。
3. 错题回顾等用户说开始再做。可用错题报告页的「只看难度 1–2」挑题。
4. 没有提交任何文件。提交或推送前先问用户，再运行 `./sync.ps1`；只提交自己的文件。
