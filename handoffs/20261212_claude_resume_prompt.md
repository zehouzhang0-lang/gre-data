# 换设备续做 · 开场 prompt（2026-12-12）

记录者：Claude（与 Codex 协作）

在另一台设备上新开 Claude Code 会话时，把下面「复制这段」整段粘贴进去即可。它会让新会话拉取仓库、读完进度、接着 Verbal 冲刺往下做。

## 新设备的前提

- 已装 git，并能访问 `https://github.com/zehouzhang0-lang/gre-data.git`（第一次用 `git clone`，之后用 `git pull`）。
- 用同一个 claude.ai 账号登录：模考台的题组和作答记录存在 artifact 数据库里，换设备也能看到。
- 想让 Claude 读 bibiji 模考数据，需要在那台电脑的 Chrome 装上并连接 Claude in Chrome 扩展，并已登录 bibiji.site。

## 复制这段

```
你接手我的 GRE 备考，用中文跟我沟通（英文只用于原题和单词）。考试是 2026-12-17 14:15，在吉隆坡。目标 V150 / Q170 / AW3.5。

先做这几步，再回复我：
1. 进入 GRE 仓库目录（没有就先 git clone https://github.com/zehouzhang0-lang/gre-data.git），运行 git pull --rebase --autostash。失败就停下告诉我，不要 reset 或强推。
2. 按顺序读：CLAUDE.md（没有就跳过）、AGENTS.md、profile.md、scores.md、handoffs/20261212_claude_resume_prompt.md（本文件下半部分是给你的交接说明）、verbal/claude_memory.md。数学看 handoffs/20261212_claude_quant_handoff.md 和 quant/claude_memory.md；写作看 analytical-writing/claude_memory.md（如果已推送）。
3. 读 verbal/reviews/claude-daily/20261212_claude_mock15_review.md，这是最新一场模考的讲解。
4. 用 db_query 查 Verbal 模考台（artifact slug 472fd416-9946-4117-9f12-0a3a654d2935）的 sessions，找出我最近做完的题组，按 verbal/practice/20261211_claude_sprint_key.md 批改。
5. 然后用几句话告诉我：现在的进度、今天该做哪几组、以及你批改的结果（如果有新做的）。

规矩：
- 单题讲解要有完整中文翻译，逐个讲每个选项（核心义、语境义、为什么选或排），六选二要说明两个答案为什么等价。
- 新建的文件名带 claude，正文写「记录者：Claude（与 Codex 协作）」。
- 提交和推送之前先问我。只提交你自己改的文件；不要用会 git add -A 的 sync.ps1 一次性全提交。
- 不要推送 materials/files 下的题库 PDF 和 private/ 目录；仓库是公开的。
```

---

## 给新会话的交接说明（Verbal）

### 最新成绩

| 模考（bibiji 全真，站点换算） | 日期 | V | Verbal 对题 | Q |
|---|---|---|---|---|
| 13 | 12-10 | 145 | 10/27 | 165 |
| 14 | 12-11 | 149 | 13/27 | 168 |
| 15 | 12-12 | **153** | 16/27 | 165 |

- 模考 15 阅读只错 5 道（模考 14 错 10 道），填空错 6 道，其中 4 道的线索词就在空格旁边。
- 反复出现的问题：
  - 六选二两个词不成对。
  - 不先自己预测一个词就看选项。
  - 阅读选了原文没有的内容。
- sangfroid（4173）和 Picasso（1110）两题已经错了两次。

### 每天的冲刺题（12-12 到 12-16）

- 预测题库剩下的 277 道单空和六选二按优先度分成 19 组，**已全部写进模考台**：
  - 12-12：s01–04
  - 12-13：s05–08
  - 12-14：s09–12
  - 12-15：s13–16
  - 12-16：s17–19
- 每组 16 分钟，s19 只有 8 分钟。
- 答案、题库编号和理由在 `verbal/practice/20261211_claude_sprint_key.md`。
- 批改时从 sessions 里取 `setId` 对应、`done=true` 的最新一条记录。
- 写讲解时题干和选项要从 DB 的 `sets/<id>` 读：题库 PDF 不在仓库里，新设备上没有。

### 模考台

- 链接：https://claude.ai/artifact/9nr5v2vm3PCfgdkN9cJ1Rn
- 源文件：`verbal/practice/exam-ui/index.html`
- 功能：
  - 「保存退出」：首页会出现「继续」卡片，计时从剩余时间接着走。
  - 「标生词」：标的词存进 `words/<id>`，`zh` 字段为空。新会话要给这些词补中文释义（用 db_write merge 写 `zh`）。

### 还没做的 Verbal 题组

- `2026-12-11_day04b`：短阅读 R8、R31，共 6 题。
- `2026-12-11_review01b`：错题回顾短阅读，4 题。
- `2026-12-10_day03c`：Day 3 补做，10 题。用户已决定往后放。

### 词汇

- `vocab/20261211_claude_wrong_option_words.md`：错题选项全量词表，2296 词。
- 先背第一部分「漏掉的正确答案」，818 词。

### 抓 bibiji 模考数据的方法

详见 `verbal/claude_memory.md` 里模考 15 那一节：

- 练习记录在 `/nav/personal/record`，错题本在 `/nav/personal/wrongs`。
- `/api/question/search` 不能直接重发，要装 fetch/XHR 钩子，然后点页面上的筛选按钮，读页面自己发出的请求的响应。
- 点题目卡片会触发 `get_detail` 请求，能拿到完整题干、选项和答案。

### 新设备上没有的东西

- `materials/files/` 里的题库 PDF。
- `private/claude_sprint/`：生成冲刺题组的脚本和数据。题组已经在 DB 里了，不需要它们。
- 旧设备 scratchpad 里的临时文件。
