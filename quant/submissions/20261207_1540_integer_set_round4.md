---
schema_version: 1
date: "2026-12-06"
recorded_at: "2026-12-07T15:40:00+08:00"
started_at: null
mode: quant
source:
  material_id: mixed_quant_900_and_170
  unit: integer_round_4
  question_range: "1-12"
  page_range: null
timed: null
duration_min: null
total: 12
answered: 10
correct: 7
accuracy: 0.5833
answer_source: coach_verified
answer_record: handoffs/20261207_1530_quant.md
question_types:
  - {type: multiple_choice, total: 3, correct: 2}
  - {type: numeric_entry, total: 2, correct: 1}
  - {type: single_choice, total: 5, correct: 4}
  - {type: quantitative_comparison, total: 2, correct: 0}
content_areas:
  - {area: arithmetic, total: 8, correct: 5}
  - {area: data_analysis, total: 4, correct: 2}
errors:
  - {question_id: "3", tag: concept_gap, user_answer: null, correct_answer: A, technique_ids: [q_choose_representation]}
  - {question_id: "6", tag: setup_error, user_answer: "1352000", correct_answer: "2433600", technique_ids: [q_translate_constraints]}
  - {question_id: "7", tag: pending_confirmation, user_answer: "A、B?、C", correct_answer: ABC, technique_ids: [q_qc_counterexample]}
  - {question_id: "10", tag: concept_gap, user_answer: C, correct_answer: B, technique_ids: [q_translate_constraints]}
  - {question_id: "12", tag: setup_error, user_answer: null, correct_answer: B, technique_ids: [q_translate_constraints, q_error_checklist]}
calculator_used: null
technique_ids: [q_translate_constraints, q_choose_representation, q_qc_counterexample]
---

# 整数专题第四轮 12 题（12 月 6 日晚批改）

记录者：Claude（与 Codex 协作），据 Codex 对话的批改原文补记

题目和逐题讲解全文见 [handoffs/20261207_1530_quant.md](../../handoffs/20261207_1530_quant.md) 第一部分。那份交接没有写各题的原书题号，所以 `source` 只记为《900 题》和《170 难题》混合。答案由教练逐题核验（`coach_verified`），不是出版方答案表。用时未知。

**计分**：确认答对 7 题。第 7 题照片中 A、B、C 都有圈记，B 旁有问号，暂不计分。若本人确认选 ABC，就是 8/12。第 3、12 题没有看到最终答案，记为未作答。未查到这套题对应的平台事件，不存在重复计数。

| 题 | 考点 | 原答 | 参考 | 结果与证据 |
|---|---|---|---|---|
| 1 | 最简分母为 30（多选） | ADE | ADE | 对。已检查约分后的分子与 30 是否还有公因数 |
| 2 | 最简分母为 24 的计数 | 8 | 8 | 结果对，但草稿疑似勾了 75、漏了 115，过程待核 |
| 3 | 循环小数化分数后求最大值 | 未答 | A（296） | 尚不会“乘 100 后相减” |
| 4 | 百位为奇数的三位数 | D | D | 选对，但草稿把每组写成 90 个（实际 100 个） |
| 5 | 密码计数 | D | D | 对，3×8×7 |
| 6 | 两种车牌结构 | 1,352,000 | 2,433,600 | 两类结构数量不同，却直接乘 2 |
| 7 | 极差构造（多选） | A、B?、C | ABC | 待本人确认 |
| 8 | 25! 的因数 | E | E | 对，识别出质因子 29 |
| 9 | 奇偶“可能”（多选） | ABE | ABE | 对，E 用了具体例子 |
| 10 | 减法余数 QC | C | B | 没有把 −1 调整为 2（mod 3） |
| 11 | 餐桌人数极值 | D | D | 对，达到上界的安排未写全 |
| 12 | 3^k mod 13 后再取余 QC | 未答 | B | 套用了个位循环（mod 10）|

## 下次检验

- 余数问题先注明“mod 几”；出现负余数就加除数，调整到标准范围。
- 有多种结构的计数题，每种结构分开写乘法式，再相加。
- 极值题同时写出上界和一个能达到上界的例子。
- 构造型多选题，每一项都写一组完整例子。
