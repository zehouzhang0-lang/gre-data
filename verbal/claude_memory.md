---
schema_version: 1
kind: subject_memory
subject: verbal
created_at: "2026-12-07"
updated_at: "2026-12-07"
timezone: Asia/Kuala_Lumpur
---

# Verbal 持久记忆（Claude）

记录者：Claude（与 Codex 协作）

本文件是 Verbal 专用会话的接续入口。每次练习后更新「进度与断点」「待复测」「下次接续点」三节。权威规则见 `AGENTS.md`；单题讲解须给完整题干中文翻译，并逐项讲解全部选项。

## 考试与目标

- 考试：2026-12-17 14:15，吉隆坡。Verbal 目标 150。
- 当前水平：bibiji Verbal 自估约 135+（11-21 自报，未核验）。没有官方或可比的计时模考 Verbal 分数。
- BBGRE 模考 8、9（12-06）的分数未记录，待用户补报。

## 进度与断点

### 词汇

- 系统词表停在 9 月（`vocab/days/` 只到 day02；9-10 自报约到 Day 4）。11-22 的图书馆 100 词作业状态为 `prepared_not_started`。
- 考前策略：不再推进新词表，改为回访 SE 错题中的等价词和易混词（来源：`verbal/reviews/bbgre-se-20261203/daily-knowledge-request.md`，16 个辨析点）。
- 2026-12-07：已发出第一轮等价词回访（A 部分 12 词中文核心义，B 部分 4 对等价判断），等待作答。

### SE

- BBGRE 六选二错题 279 条记录（278 道题）已全部复盘归档：`verbal/reviews/bbgre-se-20261203/`。
- 语义待复核：SE-021（词义等价未确证）、SE-153（排他证据不足）。
- 12-06 做了「会员·六选二 47」，结果未记录。
- mastery：`v_se_dual_equivalence` = learned（证据止于 9 月；12 月错题尚未写入 mastery）。

### TC

- 模考 8（12-06 15:15）错 2 道：
  - 单空（难度 2）：研究所网站 dross 题，空格与 free 并列，由 but fortunately 与 dross 取反。
  - 双空（难度 5）：British monarchy / Scandinavian counterparts，rather than 取反。
- 仓库只有题干，**没有选项、用户原答案和站点答案**。复盘前须请用户提供选项和原答案。
- mastery：`v_tc_logic_map`、`v_tc_multi_blank_consistency` = learned（证据止于 9 月）。

### RC

- 仓库无近期 RC 练习记录。`v_rc_*` 三项均为 unknown。尚无证据。

## 高频错因（BBGRE SE 归档，用户本人勾选）

- 线索词识别不清：90 条。
- 词汇辨析不清：87 条。
- 典型模式（见 16 个辨析点）：
  - 只凭两个词近义就配对，没检验整句含义（SE-272 waning/undermining、SE-263）。
  - 把局部名词或修饰当判断依据，漏掉整句评价方向（SE-264、SE-271）。
  - 没有显眼 but 时漏读让步（SE-278 As much as）。
  - 形近词混淆：exculpate / extirpate，antipathy / apathy。
  - 频率、强度、规则性等尺度混用（SE-277），显著与可信混用（SE-267）。

## 用户偏好

- 中文讲解为主，GRE 术语保留英文。
- 用户自评有一定词汇基础；习惯用有道查词并抄例句生词（9 月方法）。
- 曾在笔记中写「永远相信第一直觉」（SE-263）。教练立场：第一直觉只当候选，须做整句检验。
- 用户同期赶作业：MPU2.2 小组项目 12-11 17:30 截止，CYS302 个人作业 12-18 17:00 截止。

## 待复测词和题

- 词：exculpate、impugn、antipathy、apathy、dissemble、mendacity、perspicacity、lacuna、insalubrious、exigent、sanctimonious、flout（12-07 回访 A 部分）。
- 等价对：tantamount to / synonymous with、waning / undermining、noxious / dreary、tenacity / resolve（12-07 回访 B 部分）。
- 题：SE-021、SE-153（语义待复核）；模考 8 两道 TC（待复盘）。

## 错题回访计划（2026-12-07 用户指定）

- 用户要求：今天起复习 BBGRE 错题，**每天 30 道**，每题五段：原题+翻译 → 选项+翻译 → 方向词 → 线索词 → 考点易错点。用户的等价词回访题（12-07 发出）暂不作答，改走错题回访。
- 数据来源：用户已在内置浏览器登录 bibiji.site（12-07）。错题本共 591 题（含数学、阅读）。读取方法：错题本 → 填空筛选 → 点题打开详情 → 临时打开「显示答案」读「我的答案 / 正确答案 / 解析」，读完关闭。
- 顺序（最新优先）：
  - Day 1（12-07）= N001–N030：12-03 20:25 之后新增的填空错题前 30 道。讲义 `verbal/reviews/claude-daily/20261207_claude_new_day01.md`。
  - Day 2 = N031–N064（34 道），原始数据在 `20261207_claude_new_wrongs_raw.md`。
  - 之后：12-03 归档 SE-279 → SE-001（第 1 段 SE-279–250 已生成：`archive_claude_se_279-250.md`），每天约 30–35 道。
  - 旧 TC（单/双/三空，约 150–160 道，从未复盘）和阅读错题尚未抓取。12-16 前讲不完全部，需用户定优先级。
- 模考 8 的 Verbal 错题实际是 6 道：TC 3 道（N008–N010）+ SE 3 道（N011–N013），不是交接说明里的 2 道。

## 12-07 新增错题的错因规律（N001–N030，教练归纳）

- 约 2/3 的题选了**不成对**的两个词（N001、N002、N013、N015、N017、N022–N024 等）。最先要练的是：先在六个选项里找出同义对，再代入。
- **维度混淆**：rarely/hardly（频率 vs 程度，N014）、copious/valuable（数量 vs 质量，N008）、downplay/preclude（态度 vs 结果，N007、N029）、misinformed/omitted（说错 vs 漏说，N027）、embodiment/acme（代表 vs 最高，N026）。
- 被刺眼的单词带偏：wailing → 悲伤（N005）、once upon a time → antiquated（N023）、pronouncements → 口才（N018）。
- 待背词：refractory、broach、perennial（河流义）、discomfiture、apogee/acme、purveyor、stinting、pedestrian（形容词义）、tractable、equivocal、dross、anachronistic、emulate、deferential。

## 预测题库总冲刺（2026-12-08 起，用户指定）

- 每天：单空 + 六选二 30 题 → 短阅读若干 → 复习 BBGRE 错题和预测题错题。
- 题库（12-08 从微信收到，已复制到 `materials/files/预测题库*.pdf`；PDF 被 .gitignore 忽略，**未推送**。仓库是公开的，推送前须用户明确同意公开）：
  - `预测题库_bank12_supplement_v1.pdf`：12-05 补充版，TC/SE 24 题 + 6 篇阅读，答案在文末。优先做。
  - `预测题库01_单空与六选二.pdf`：编号 #N / 550，去重后约 368 道可用（单空约 86、六选二约 280）。文字层重复且没有空格线，用 `pdftotext -raw` 抽取后去重；空格位置由教练补。只有答案，没有解析。
  - `02_短阅读与信息题及逻辑单题`、`03_双空与三空`、`04_其余阅读`：尚未细读。
- 题库答案非 ETS 官方，个别可疑（如 S#18 给 A C，按语境更像 C F），批改时要独立核验。
- 进度：Day 1（12-08）= 补充版 S#2–S#24 中的 11 道单空/六选二 + 01 库 #25–#87 中的 19 道 + 补充版 Reading #6、#7。题目在 `verbal/practice/20261208_claude_pred_day01_questions.md`。下次从 01 库 #92 往后接。
- 发现与 BBGRE 重题：01 库 #78 = BBGRE N045（太空/海洋 rudimentary/sketchy）。

## 下次接续点

1. 等用户读完 Day 1（N001–N030），回答提问；然后出 5–8 道原创小测，覆盖上面的「维度混淆」和待背词。
2. Day 2：用 raw 文件写 N031–N064 的五段讲义。
3. 用户 12-07 决定：**考前先只讲六选二**，旧 TC 和阅读错题暂不排。排期：12-07 Day 1（N001–N030）→ 12-08 Day 2（N031–N064）→ 12-09 至 12-16 每天约 35 道归档 SE（SE-279 → SE-001），12-16 讲完。
4. 12-07 的等价词回访题未作答，可并入小测。

## 答题界面（2026-12-08 建，记录者：Claude）

- 页面「Verbal 模考台」，artifact slug `472fd416-9946-4117-9f12-0a3a654d2935`，链接 https://claude.ai/artifact/9nr5v2vm3PCfgdkN9cJ1Rn（仅本人可见）。源文件 `verbal/practice/exam-ui/index.html`。
- 通用机考样式（Mark / Review / Back / Next、倒计时可隐藏、阅读左右分屏），不带 ETS 名称或标志。
- 题组：Claude 用 db_write 写 `sets/<日期>_dayNN`，字段 `{id,title,minutes,items:[{id,label,kind:tc1|se|rc,prompt,options,passage?}]}`；不含答案。Day 1 已写入 `sets/2026-12-08_day01`（34 题，40 分钟）。
- 作答：页面写 `sessions/<setId>_<时间戳>`，含 answers（字母数组）、marked、spent（每题秒数）、left、done。批改时 db_query `sessions`，取 done=true 的最新一条。
- 规则：sets 所有人可读、仅 owner 写；sessions 仅 owner 读写。

## 预测题 Day 1 结果（2026-12-08，记录者：Claude）

- 填空 21/30，阅读 2/4，合计 23/34；40 分钟到时自动交卷，填空平均 65 秒/题。讲解：`verbal/reviews/claude-daily/20261208_claude_pred_day01_review.md`。
- 错题：Q2 Q3 Q5 Q15 Q22 Q23 Q24 Q27 Q29 R2-2 R2-3。
- 主要病因：六选二选的两项不成对（5/9），延续 12-07；其次是漏看结构词（not…but instead / thus / because）；还有同义的一对选对了但逻辑方向反了（Q23 DE、Q27 BE、Q29 AC）。
- Q24 = BBGRE N045，第二次错在 confusing（「了解多少」的维度错成「清不清楚」）。
- 题库答案存疑：S#4（Q2）题库 AE，Claude 判 BD；S#18（Q9）题库 AC，Claude 判 CF。
- 新增要记的词：invaluable（≠没价值）、rudimentary、sketchy、unwieldy、cluttered、inherent in / intrinsic to、disdain / scorn、ennoble / dignify、surmise / infer。
- 12-08 进度（记录者：Claude）：BBGRE 新错题在对话中已讲到 N035（N024–N030 补讲，N031–N035 新写入 `verbal/reviews/claude-daily/20261208_claude_new_day02.md`）。下一题 N036。
- 12-08 用户自述薄弱点（记录者：Claude）：看到 though / although 就默认空格取反。已讲：先处理外层逻辑（冒号、同位语），再处理内层；空格和线索在同一半句就取同，隔着让步词就取反，而且反的是「预期」，不是字面反义。3 道自测小题全对（位置都判断对了；措辞要贴合搭配：理论被 dismissed 的反面是 accepted，reputation 应填 secure / established）。

## 综合诊断（2026-12-08，记录者：Claude）

- 全文：`verbal/reviews/claude-daily/20261208_claude_verbal_advice.md`。
- 归档里有 239 道六选二可按站点列出的同义对核对：70%（168）选的两个词不同义，其中 112 道已选中一个正确词，第二个配错；30%（71）选了同义对但方向反了。12-03 后新增的 62 道里，52% 是「选中一个对的，第二个配错」。
- 核心规则：第二个词必须和第一个词同义，找不到就回头重判。另有 60 秒流程：遮住选项预测 → 找同义对 → 定方向和维度 → 代入检验。
- 已建议：每天开头先复测前一天的错题；BBGRE 归档改为「配对快练」（方案 A），用户尚未选择。

## BBGRE 模考成绩（2026-12-09 从 bibiji 练习记录读取，记录者：Claude）

| 模考 | 日期 | 部分 | 分数 | 正确 |
|---|---|---|---|---|
| 3 | 10-30 | V | 136 | 6/27 |
| 4 | 11-26 | V | 145 | 10/27 |
| 8 | 12-06 | V | 147 | 12/27 |
| **11** | **12-09 15:01–15:43** | **V** | **150** | **13/27** |
| 5 / 7 / 9 / 10 | 12-02 至 12-07 | Q | 157 / 158 / 162 / 159 | 14 / 14 / 19 / 17（满分 27） |

- 模考 11 是第一次达到 V150 目标。站点显示的复盘进度为 3/27。
- 模考 11 错 14 道，均已进错题本（错误时间 12-09 15:43）：
  - TC 5 道：三空 3 道（encyclopedia、museum design、methane），单空 2 道（virulent、microorganisms）；
  - 六选二 2 道（yoga、weeds）；
  - 阅读 7 道（fire trucks 逻辑单题、shifting baseline、Chumash 词汇题、river science 3 道、business historians）。
- 判断：六选二已不是主要失分点，阅读和三空成了最大的缺口。下一步优先复盘模考 11 的这 14 道。
- 12-09 预测题 Day 2 已放进模考台（记录者：Claude）：复测 10（sets/2026-12-09_day02r）、填空 30（day02a，取 01 库 #92–#388 中较干净的 12 道单空和 18 道六选二）、阅读 7（day02b，补充版 Reading #15、#17）。答案在 `verbal/practice/20261209_claude_pred_day02_key.md`。补充版的单空和六选二已经用完；补充版 Reading #19 就是模考 11 的 Chumash 题。
- 12-09 预测题 Day 2 填空结果（记录者：Claude）：32 分钟到时，答了 27 题，对 17 题（第 18 题按 Claude 判的 C 算对）。错题：2 3 4 7 10 19 20 23 24 25；28–30 未答。平均 71 秒/题，比昨天慢；用户说累了。其中 6 道是两个词不成对（7 10 19 20 23 25），2 道成对但方向反了（2 4），2 道是单空（3 24）。复测 10 题和阅读 7 题未做，完整讲解待写。
- 12-09 复测（记录者：Claude）：10 题对 9 题，用时 3.5 分钟。只错复7（digital archives，选了 B F，正确是 D F），第二次错，又是两个词不成对。阅读 7 题未做。
- 12-09 阅读（记录者：Claude）：R15（no-plow maize）4/4 全对，但用时约 9 分钟（每题约 2.2 分钟，偏慢）。R17（Mars）因图书馆闭馆没认真做（后两题各用 2–3 秒），不计分，答案也没告诉用户，留到明天重做。

## 模考 13 · 第一次整体模考（2026-12-10，记录者：Claude，数据读自 bibiji 练习记录和错题本）

- 14:06–16:08，全真模考（含作文），**V145 / Q165**，总计 54 题对 33 题。Q 错 4 道（对 23），所以 V 是 27 题对 10 题、错 17 题。
- Verbal 17 道错题：
  - 阅读 11 道：Knights of Labor 中篇 3 道、Swedish wages 中篇 3 道、1838 短篇 2 道、Martineau 短篇 1 道、Ethel Waters 短篇 1 道、gravel truck 逻辑加强题（难度 5）1 道；
  - TC 5 道：单空 2 道（neural activity、deficit）、双空 1 道（no longer … worries）、三空 2 道（anonymous sources、science education）；
  - 六选二 1 道（Golgi）。
- 对比模考 11（单考 V150，阅读错 7 道）：六选二依旧稳，阅读错题从 7 道增至 11 道，两篇中篇各错 3 道。整场 2 小时，疲劳可能有影响，Verbal 放在哪个位置待确认。
- 结论：阅读，尤其是中篇的推断题和事实信息题，是当前头号失分点。

## 做题情况汇报页（2026-12-10，记录者：Claude）

- 页面「Verbal 做题情况汇报」：https://claude.ai/artifact/5WKqgX96wLHq1WcT93Nqki（slug 247cbbef-6c5a-4959-bcbb-786f49bdec0f，仅本人可见）。数据是 4 个附件 CSV（mocks、mockwrongs、practice、secauses），以后有新成绩就替换对应的 CSV。
- 用户 12-10 定的重点：**稳住单空和六选二，突击短阅读**。中长阅读不专门刷，只练考场止损（读文约 3 分钟、每题约 1 分钟，卡住就标记后走）。
- 截至 12-09 的练习合计：单空 12/15（80%），六选二 35/52（67%），短阅读 6/8（75%，每题 2 分钟以上，偏慢）。六选二错题里「两个词不成对」约占 70%（180/256）。
- 建议的每日安排（12-11 至 12-16）：先复测前一天错题 → 单空加六选二 20 题，限时 20 分钟 → 短阅读 3 篇，严格计时；12-14 或 12-15 再做一次整套模考；12-16 只复测，不做新题。

## 错题分析报告页（2026-12-10，记录者：Claude）

- 页面「Verbal 错题分析报告」：https://claude.ai/artifact/TU9xG3LP6U1nkTu5Qrk3qr（slug d658344b-6e01-43cc-85e6-9ffb05c6d281，仅本人可见）。数据是附件 wrongs.csv（117 道错题逐题清单，含逻辑位置和错因标注）和 words.csv（易混词与待背词）。生成脚本在 scratchpad 的 dash2/mk.mjs，scratchpad 可能被清空。
- 117 道错题：六选二 81、单空 8、双空/三空 8、阅读 18、逻辑单题 2。
- 六选二错因：两词不成对 41，成对但方向或维度错 24，未判定 16。不成对的 41 道里，有不少是已经选中一个正确词、第二个配错。
- 逻辑位置：转折/让步 26，冒号/分号/同位解释 19，因果/目的 10，无显性逻辑词 8。
- 模考阅读错题：推断题和事实信息题最多。
- 重复错 3 道：N045（rudimentary/sketchy）、N063（sound/unassailable，同 SE-267）、复测 7（digital archives）。
- 12-10 更新（记录者：Claude）：用户要求「所有错题」，错题报告改为全量。数据来自 bibiji 错题本，共 636 道，去掉数学和作文后 Verbal 568 道（10-30 至 12-10），另加预测题库 22 道，合计 590 道。附件为 wrongs_all.csv 和 causes.csv（归档的六选二错因统计）。
  - 按题型：六选二 414（70%），单空 85，双空 11，三空 16，短文章 31，中长文章 28，逻辑单题 5。
  - 按站点难度：难度 1–2 的「简单题」共 217 道，约占有难度标记的错题的四成。
  - 填空错题的逻辑词类别：转折/让步 129，冒号/分号/同位解释 117，因果 62，并列/类比 39，否定/程度 30。
  - 阅读错题：推断 25，事实信息 11，目的 8。
  - 注意：bibiji 错题本对同一道题只保留最近一次做错的记录，看不出哪些题错过多次。
  - 读取方法：用 Chrome 逐页翻「Go to next page」，抓 main 的 innerText，按「错误时间」切分。导出时把结果写进页面里的 pre，再用 get_page_text 读取（javascript 的返回值超过约 1000 字会被截断）。
- 12-10 预测题 Day 3 已放进模考台（记录者：Claude）：day03a 是单空 8 道加六选二 12 道，20 分钟，取 01 库 #136–#307 中没做过的题；day03b 是 02 库短阅读 R1、R5、R7，共 6 题，9 分钟。答案在 `verbal/practice/20261210_claude_pred_day03_key.md`。用户 12-10 说：先做新预测题，错题回顾往后放，之后每天大量复习。01 库 #165 = N001，#174 = N035，可以留作复测题。
- 12-10 预测题 Day 3 结果（记录者：Claude）：20 分钟到时只答了 14 题，对 8 题（六选二 6/9，单空 2/5），15–20 题未答，短阅读没做；用户说太累。
  - 错题：2、12 是让步/转折方向判反（12 题又是「看到 while 就取反」）；10 没抓住同位语复述 implores；9 是同义对但维度错；11 选中一个、第二个配错；13 两个都没中。
  - 平均 86 秒/题。标记的 6 题里错 4 题。
  - 讲解：`verbal/reviews/claude-daily/20261210_claude_pred_day03_review.md`。下次先做 15–20 题和短阅读 6 题。
- 12-10 Day 3 短阅读（记录者：Claude）：只做了 R1 的两题。第一次计时作答 R1-1 选 C（错，用时 388 秒），R1-2 选 B（对，143 秒），到时交卷。第二次重开把 R1-1 改成 D（对），没有交卷。R5、R7 共 4 题未做，下次接着做。短阅读速度是大问题：一题 6 分半。

## 模考 14 · 第二次整体模考（2026-12-11，记录者：Claude，数据读自 bibiji 练习记录和错题本）

- 15:01–17:33，全真模考，**V149 / Q168**，54 题对 38 题。错题本里本场 Q 错 2 道、V 错 14 道，所以 V 是 27 题对 13 题。
- 对比模考 13（V145，V 对 10 题）：V 多对 3 题、+4 分，回到模考 11（V150）的水平。
- Verbal 14 道错题：
  - TC 3 道：单空 mountain pine beetle（难度 1，冒号 + not … native）、双空 students / board of trustees impasse（难度 5，since）、三空 statistics（难度 4，although）。
  - 六选二 1 道：Fine leavens her work with humor（难度 2，though）。
  - 阅读 10 道：clouds / climate 中篇推断 2 道；Julia Child 短篇推断 1 道、逻辑 1 道；Nok iron smelter 短篇主旨 1 道、事实信息 1 道；Blood and Wolfe relative resources 短篇推断 1 道；arctiid moths / bats 逻辑加强题（难度 5）1 道；Lowell mill towns 中篇事实信息 1 道、词汇 1 道。
- 结论：填空只错 4 道（六选二仅 1 道），阅读错 10 道，仍是头号失分点；短篇错了 5 道，比中篇还多。阅读错题里难度 1–2 的有 6 道。
- Julia Child 篇可能就是 02 库 R8（cooking），待核对；若是，R8 不能再当新题用。
- 12-11 已逐题读取选项、用户答案和站点答案，讲解写在 `verbal/reviews/claude-daily/20261211_claude_mock14_review.md`（站点答案经 Claude 核验，无异议）。
  - 填空 4 道里有 3 道，答案线索就在空格旁边（native、"but we could be wrong"、mincing no words），但用户没先自己预测就看选项。六选二 Fine 题又是第二个词配错（demanding ≠ harsh）。
  - 阅读 10 道里有 6 道选了原文没有的概念（信息过时、谁更先进、家务种类、争抢劳动力等）。
  - 读取方法：在错题本点任一题进入详情页，打开右上角「显示答案」开关后，页面会显示「我的答案 / 正确答案」。左侧题目卡片是 class 为 `_search_1yaeq_28` 的元素的父元素，用 JS 逐个 click，再抓 main 的 innerText（从「我考过」到「我要提问」）。刷新页面后，开关自动复位为关。
- 12-11 Day 3 补做题组已放进模考台（记录者：Claude）：`sets/2026-12-10_day03c`，含填空 15–20 和短阅读 R5、R7，共 10 题，12 分钟。答案沿用 day03 的答案文件。

## 错题回顾 1（2026-12-11，记录者：Claude）

- 用户 12-11 决定：今天先回顾旧错题，Day 3 补做（sets/2026-12-10_day03c）往后放。选题要综合考虑用时、用户笔记、常错题型和知识点。
- 数据：通过 Chrome 读取 bibiji 错题本的 `/api/question/search` 响应（错题本页每页 100 题，共翻 7 页），得到 582 道 Verbal 错题。每题有：错误次数/练习次数（`craft.wrong.count`）、最近一次的答案、用户笔记（`craft.note.text_input`）、勾选的错因 id（`craft.note.review.reasons`）。bibiji 不提供每题用时；用时只有 Verbal 模考台里的预测题有。
  - 错因 id 对照（用 12-03 归档反推）：21001 没识别取同/取反；22001 线索词识别不清；23001 词汇辨析不清；24001 修饰/主从关系；24002 复杂句结构；25001 误解整体语气；25002 推断含义错。
  - 错过 2 次以上的有 39 道。
  - 题目详情：在详情页逐个点开题目，截获 `/api/question/get_detail` 的响应，里面有完整题干、选项、标准答案和解析。做法：页面里包一层 window.fetch 记录响应，再用 JS 依次点击题目卡片。一次 JS 执行超过 45 秒会超时，但页面里的循环会继续跑。导出时把文本放进 main 里的 pre，用 get_page_text 分批读，每批 4 万字以内。
- 题组：`sets/2026-12-11_review01a`（填空 17 题，17 分钟），`sets/2026-12-11_review01b`（短阅读 4 题，7 分钟）。答案、选题依据和下一轮候选都在 `verbal/practice/20261211_claude_review01_key.md`。
- 9131（dark matter，sound/unassailable）就是 N063 / SE-267，已经错了 3 次。
- 12-11 错题回顾 1 · 填空结果（记录者：Claude）：17 题对 9 题（单空 4/7，六选二 5/10），14 分钟做完，平均 51 秒/题。讲解在 `verbal/reviews/claude-daily/20261211_claude_review01_graded.md`。
  - 错：1、2、5、6、8、9、12、17。六选二错的 5 道里，4 道两个词不成对，1 道（defend/support）是同义对但方向反了。
  - 第 5（self-serving）、6（eschew/avoid，第 4 次错）、17（punctuated/intermittent）三题，选的答案和上次一模一样，明天必须复测。第 9 题只用了 18 秒，用户自己的笔记里就写着答案。
  - 做对：第 4 题（sound/unassailable，之前错了 3 次）、第 15 题（while 不一定取反）。
  - 短阅读 review01b 4 题还没做。
- 12-11 预测题 Day 4 已放进模考台（记录者：Claude）：day04a 单空 6 + 六选二 9，16 分钟（01 库 #308–#686）；day04b 短阅读 R8、R31 共 6 题，9 分钟。答案在 `verbal/practice/20261211_claude_pred_day04_key.md`。生成脚本 mkday04.mjs 在 scratchpad 283322882079。
- 12-11 预测题 Day 4 填空结果（记录者：Claude）：7/15（单空 2/6，六选二 5/9），15 分钟做完，平均 61 秒/题。错 2 3 4 6 7 10 13 14。六选二 3 道不成对（2 verbose/succinct 互为反义、3、6），1 道成对但方向反了（14 limited/constrained）。单空 4 道错题的线索都在句内（分号解释、apocalyptic、departure from、despite）。短阅读 day04b 未做。批改：`verbal/reviews/claude-daily/20261211_claude_pred_day04_graded.md`。
- 12-11 模考台新功能（记录者：Claude）：「保存退出」（首页出现「继续」卡片，计时从剩余时间接着走）；「标生词」开关（开启时点单词存进 DB `words/<id>`，点选项不会作答），首页「生词本」可查看/移除。用户标的词由 Claude 用 db_write merge 补 `zh` 字段。已在浏览器实测通过，测试记录已删。
- 12-11 冲刺计划（记录者：Claude）：预测题库剩余 277 道单空 + 六选二按优先度分成 19 组（每组约 3 单空 + 12 六选二，16 分钟），以前在 bibiji 错过的 75 道、含转折/让步/冒号的排在前面。12-12 s01–04、12-13 s05–08、12-14 s09–12、12-15 s13–16、12-16 s17–19。答案在 `verbal/practice/20261211_claude_sprint_key.md`；组数据在 `private/claude_sprint/`（不入库）。DB 目前只写了 s01–s04，其余每天写入当天的。
- 12-11 错题选项词表（记录者：Claude）：`vocab/20261211_claude_wrong_option_words.md`，2296 词，分三部分：漏掉的正确答案 818、误选 540、其余干扰 938。

## 模考 15 · 第三次整体模考（2026-12-12，记录者：Claude，数据读自 bibiji 练习记录和错题本）

- 14:48–16:54，全真模考，**V153 / Q165**，54 题对 39 题。错题本里本场 V 错 11 道、Q 错 4 道，所以 V 是 27 题对 16 题，比模考 14 多对 3 题、+4 分，是目前最高。
- Verbal 11 道错题：填空 6 道（单空 3：171 baseless、4173 sangfroid、4263 natter；六选二 2：1110 Picasso、11509 contemplative/ruminative；三空 1：3255 biographies）；阅读 5 道（1725 非洲民族文学句子作用、1732/1733 爵士乐与古典、3334 Fiera 宵禁削弱、11425 蚜虫与蚂蚁推断）。
- 1110 和 4173 都是第 2 次错。阅读错题从 10 降到 5，是涨分主因；填空错 6 道，其中 4 道线索词就在空格旁边。
- 讲解：`verbal/reviews/claude-daily/20261212_claude_mock15_review.md`。站点答案经 Claude 核验，无异议。
- 抓取方法更新：练习记录页是 `/nav/personal/record`（不是 records）。错题本的 `/api/question/search` 不能自己用 fetch 重发（返回空，需页面自带鉴权）；做法是装 fetch/XHR 钩子，然后点「填空」「阅读」「数学」筛选，从页面自己发的响应里按 `craft.wrong.source.name==='模考 15'` 过滤。每页 10 题，本场错题都在第一页。点卡片触发 `get_detail`，详情页点「返回」回列表。
- 12-12 冲刺 s05–s19 已全部写进模考台 DB（记录者：Claude），换设备也能直接做；修正了 3 处乱码（clichés、études、Jiménez）和两处破折号。换设备开场 prompt 在 `handoffs/20261212_claude_resume_prompt.md`。

## 模考 16 · 第四次整体模考（2026-12-13，第三方模考，记录者：Claude，数据读自 bibiji 练习报告）

- 14:44–16:49，全真模考，站点换算 **V147 / Q157 / AW2.5**（`score_kind: estimated`）。Verbal 27 题对 10 题：V1 6/12，V2 4/15。V2 落在「中等」难度。比模考 15 低 6 分、少对 6 题。
- **用时：没有超时。** V1 用 720/1080 秒，剩 6 分钟；V2 用 1075/1380 秒，剩 5 分钟。两节一共剩 11 分钟没用。
- 17 道错题按题型：
  - 双空 2 道：
    - 499 Galapagos：because 联动，选 separateness / diminished，你选了 A B。
    - 398 academic criticism：选 elitist / undesirable，你选了 rigorous。
  - 三空 2 道：
    - 6402 nonfiction vs fiction：while 取反，答案 realize / unfinished / clarity，难度 2，35 秒，你选 A C A。
    - 4312 composer pianist：答案 correlation / However / challenges，你选 C A A。
  - 单空 1 道：6679，答案 diminution，你选 sophistication。
  - 六选二 2 道：
    - 6730 Pamela：冒号解释，答案 flouts / disowns，你只用 7 秒选了 mimics / simulates。
    - 10181 food flavorings：冒号取同 contrivance，答案 artifice / illusion，你选了 convenience / expedience。
  - 短篇 4 道：
    - 3518 Mesoamerican codex（事实题，答案 B，192 秒）
    - 10147 Eliot rejoinder（答案 E）
    - 1527 wolf spider 结构题（答案 C）
    - 1526 wolf spider 能回答的问题（答案 D）
  - 中篇 5 道：
    - gull bill 2 道：6731 visual field 作用，答案 C；4391 regurgitation 推断，答案 B，用时 0 秒。
    - uranium-thorium / amino acid 3 道：3487、3488、3486，三题**一共只用了 13 秒**。
  - 逻辑 1 道：3823 Omega sleeping pills，答案 A，「另有他因」，你选了 D。
- 和模考 3、4、8、11 对比（每格是对题数，用时是两节 Verbal 合计）：

  | 模考 | V | 对题 | 单空 | 双空 | 三空 | 六选二 | 短篇 | 中篇 | 逻辑 | 用时/2460 秒 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | 3 | 136 | 6 | 1/3 | 1/2 | 0/2 | 2/7 | 1/6 | 0/6 | 1/1 | 2125 |
  | 4 | 145 | 10 | 1/2 | 0/2 | 1/3 | 4/7 | 1/6 | 3/6 | 0/1 | 2131 |
  | 8 | 147 | 12 | 1/2 | 2/3 | 1/2 | 4/7 | 2/6 | 2/6 | 0/1 | 1974 |
  | 11 | 150 | 13 | 0/2 | 2/2 | 0/3 | 5/7 | 4/6 | 2/6 | 0/1 | 1793 |
  | **16** | **147** | **10** | 2/3 | **0/2** | **0/2** | 5/7 | **2/6** | **1/6** | 0/1 | 1795 |

- 结论：
  1. **主要不是时间问题。** 用时和模考 11 几乎一样，还剩 11 分钟没用。
  2. **主要也不是词汇问题。** 填空错题里多数词不难（separateness、realize、unfinished、clarity、correlation、However）。真正生词只有 flouts、artifice、diminution、elitist 几个。
  3. **失分集中在三处：**
     - (a) V2 的中篇 uranium 3 题等于没读就猜。当时还剩 5 分钟，读这篇足够。
     - (b) 双空、三空 0/4，都是没有用空格之间的逻辑联动。because 同向，while 取反，this correlation 指代前句，空格要与 that hypothesis 呼应。难度 2 的三空只用了 35 秒。
     - (c) 短篇只对 2/6（模考 11 是 4/6）。
  4. 六选二稳在 5/7，但 6730 只用 7 秒就选了，是冲太快。
  5. 和模考 11 比，主要差在双空 −2、短篇 −2、中篇 −1。
- bibiji 的单题用时会把读文章的时间都记到这篇文章的第一题上，所以同一篇的后几题显示 0–6 秒是正常的。但 uranium 篇三题加起来只有 13 秒，确实没读。
- 抓取方法：练习记录页每行有 `button[aria-label="浏览试卷"]`，点开后页面发 `/api/exam/open`。响应约 1 MB，含各节 `time_limit_seconds`，每题的 `action.answer` / `used_time_seconds` / `result.correct`，以及完整题目数据（`data.passage` / `input_method` / `standard_answer` / `analysis`）。不用去错题本也能拿到全部题目，含做对的题。返回列表用 `history.back()`，不会丢页面里装的钩子。
- 12-13 模考 16 双空/三空 4 道、短篇错 4 道的逐题讲解（记录者：Claude）：`verbal/reviews/claude-daily/20261213_claude_mock16_review.md`。用户说「想考到 150 以上，短阅读和双空要尽量拿住」。建议考前每天：双空/三空 8 题（三步法）+ 短阅读 2 篇 + 冲刺单空/六选二 2 组。双空/三空题源用预测题 03 库（还没用过）。
- 12-13 双空、三空专项（记录者：Claude）：
  - 模考台新增题型 `kind: 'tcm'`，题目数据用 `cols: [[…],[…]]`。按列选项，每列只能选一个。字母编号为第一空 A–C、第二空 D–F、第三空 G–I。
  - 从 03 库挑了 24 道，排进三组 `sets/2026-12-14_tcA`、`2026-12-15_tcB`、`2026-12-16_tcC`，每组 5 双空 + 3 三空，限时 12 分钟。
  - 答案在 `verbal/practice/20261213_claude_tcm_key.md`。
  - 03 库题目用 `pdftotext -raw` 提取（-layout 会重影）。解析脚本在 scratchpad 081959150304/tcm。
  - 用户的生词本已有 37 个词，中文释义还没补。
- 12-13 冲刺 s05 成绩 11/15（记录者：Claude），超时交卷。错 5、7、10、11，四道都是选对一个词、另一个选了没有同义词配对的孤立选项。第 10 题还漏看了 anything but 的否定。批改见 `verbal/reviews/claude-daily/20261213_claude_s05_graded.md`。01 库 #281 的原答案 AB 有误，已改为 AD。生词本新增 11 个词，中文释义已补。
