# CLAUDE.md — Claude 与 Codex 协作说明

本仓库由 **Codex 与 Claude 共同维护**，两边记录同一位用户的 GRE 备考。工作守则以 [`AGENTS.md`](AGENTS.md) 为准，本文件只补充 Claude 专用的约定。若两者冲突，按 `AGENTS.md` 执行。

- 创建者：Claude（与 Codex 协作），2026-12-07

## Claude 的约定

- **原路径工作**：新内容一律写在本仓库现有的目录里，沿用 `SCHEMA.md` 的格式，不另建仓库。
- **标明作者**：Claude 新建的文件，文件名带 `claude`，例如 `handoffs/20261207_claude_takeover.md`；正文注明「记录者：Claude（与 Codex 协作）」。追加到已有记录时，也在该条目中注明记录者。
- **同步**：开始前执行 `git pull --rebase --autostash`（见 `AGENTS.md`）。失败就保留现场，不 reset，不强推。提交和推送前先征得用户同意，然后运行 `./sync.ps1`。
- **Codex 历史**：用户已授权读取 `C:\Users\foxeserd\.codex` 中与 GRE 有关的会话和记忆，只提取进度、偏好和断点。不得读取或输出 `auth.json`、`*secrets*` 等凭据文件，也不复述账号、令牌或预约编号。

## 入口文件

`profile.md` · `scores.md` · `SCHEMA.md` · `planning/20261122_library_sprint_plan.md` · `handoffs/` · `quant/README.md` · `verbal/reviews/bbgre-se-20261203/RESUME.md` · `analytical-writing/submissions/` · `techniques/mastery.yaml` · `materials/reviews/bbgre-20261206/`

## 首次接手待办（完成后删去本节）

1. 同步云端最新版本，并读取 Codex 中与 GRE 有关的历史。
2. 写 `handoffs/20261207_claude_takeover.md`：分词汇、阅读/填空、数学、写作、模考五项写现状和断点。
   - 考试：2026-12-17 14:15，吉隆坡。目标 V150 / Q170 / AW3.5。
   - 已知缺口：词汇记录停在 9 月；BBGRE 模考 8、9（12-06）没有记录分数。
3. 给出 12-07 至 12-16 的调整版逐日计划。用户同期还要赶两份作业，GRE 计划要给它们留时间：MPU2.2 小组项目 12-11 17:30 截止，CYS302 个人作业 12-18 17:00 截止。建议 12-12 做一次完整计时模考。
4. 集中询问用户两件事：模考 8、9 的分数；这周每天实际能学几小时。然后开始当天的第一项练习。
