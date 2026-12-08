---
schema_version: 1
date: "2026-12-07"
recorded_at: "2026-12-07T21:02:00+08:00"
started_at: null
mode: quant
source:
  material_id: quant_full_score_guide
  unit: "4.2 综合训练"
  question_range: "1,2,4,5,6,8,9,10"
  page_range: "205-210"
timed: null
duration_min: null
total: 8
answered: 7
correct: 4
accuracy: 0.5
answer_source: publisher
question_types:
  - {type: numeric_entry, total: 1, correct: 1}
  - {type: quantitative_comparison, total: 2, correct: 1}
  - {type: single_choice, total: 4, correct: 2}
  - {type: multiple_choice, total: 1, correct: 0}
content_areas:
  - {area: data_analysis, total: 8, correct: 4}
errors:
  - {question_id: "4", tag: concept_gap, user_answer: "C?", correct_answer: B, technique_ids: [q_qc_counterexample, q_di_units_base]}
  - {question_id: "6", tag: concept_gap, user_answer: null, correct_answer: E, technique_ids: [q_choose_representation]}
  - {question_id: "8", tag: edge_case, user_answer: A, correct_answer: D, technique_ids: [q_qc_counterexample]}
  - {question_id: "9", tag: misread, user_answer: ABC, correct_answer: AB, technique_ids: [q_error_checklist]}
calculator_used: null
technique_ids: [q_qc_counterexample, q_choose_representation, q_error_checklist]
---

# 《数学满分宝典》4.2 综合训练 · 第 1 批

记录者：Claude（与 Codex 协作）

题目见 [4.2 小节文件](../sections/quant_full_score_guide_4_2_numerical_methods.md)。原书右栏印有答案（出版方答案）。本人提交了两页草稿照片，用时未报。

| 题 | 原答 | 参考 | 结果与草稿证据 |
|---|---|---|---|
| 1 | 3/2 | 3/2 | 对。逐项算出第 3 到第 6 项都是 3/2 |
| 2 | D | D | 对。草稿没有写过程 |
| 4 | C?（写了“思路”二字，附问号） | B（16） | 错。最小极差应取最高者的下界 160 减最矮者的上界 144 |
| 5 | B | B | 对。列出 12.1=μ−1.5σ、17.5=μ+3σ，相减得 4.5σ=5.4，σ=1.2，μ=13.9 |
| 6 | 未答（“不知道”） | E | 草稿写了 y=(x−μ)/σ，把它当成了标准化公式。本题考的是平移不改变 SD、缩放按系数放大 SD |
| 8 | A | D | 只算了最大情形 64−45=19，没有检验最小情形 |
| 9 | ABC | AB | A、B 判断和计算都对。C 写成“1”，但极差是 2−0=2 |
| 10 | E | E | 对。由 1852 年倒推出 1848 年为 1,000，极差 32,000−1,000 |

## 错因

- **#4、#8 是同一个技能**：数据只给了区间（分组频数表）时，极差的取值有一个范围。
  - 最大极差 = 最高区间的上界 − 最低区间的下界；
  - 最小极差 = 最高者所在区间的下界 − 最矮者所在区间的上界。
  
  第 4 题问最小值，第 8 题是 QC，两端都要检验。第 8 题中最年长的 20 人是 55–64 岁的 18 人，加上 45–54 岁中最大的 2 人。极差最大可以是 64−45=19，最小可以是 55−54=1（例如 2 人 54 岁、18 人 55 岁），所以选 D。
- **#6**：y=ax+b 时，SD(y)=|a|·SD(x)，加上的常数 b 不影响 SD。比较各选项 x 的系数：1/3、1/2、1、2、3，最大是 3，选 E。
- **#9 C**：极差 = 最大值 − 最小值 = 2−0 = 2，不等于 1。待本人说明当时为什么写成 1。

## 下次检验

- 区间数据的极差题，先写出“最大可能”和“最小可能”两个式子。
- 线性变换后的统计量：均值、中位数随加减和乘法一起变化；SD、极差、IQR 只随乘法变化（乘以 |a|）。
