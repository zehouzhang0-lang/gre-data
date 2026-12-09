---
schema_version: 1
date: "2026-12-08"
recorded_at: "2026-12-08T00:00:00+08:00"
started_at: null
mode: quant
source:
  material_id: mixed_quant_900_and_170
  unit: data_analysis_round_3
  question_range: "1-12"
  page_range: "900 PDF 33/126/131/167/187/189/192/165；170 PDF 35-36"
timed: null
duration_min: null
total: 12
answered: 12
correct: 7
accuracy: 0.5833
answer_source: publisher_and_coach
answer_record: materials/answer-sources/20261203_wechat_quant900_supplement.json
question_types:
  - {type: single_choice, total: 10, correct: 5}
  - {type: quantitative_comparison, total: 1, correct: 0}
  - {type: multiple_choice, total: 1, correct: 1}
content_areas:
  - {area: data_analysis, total: 10, correct: 5}
  - {area: arithmetic, total: 2, correct: 2}
errors:
  - {question_id: "4", tag: concept_gap, user_answer: C, correct_answer: E, technique_ids: [q_translate_constraints]}
  - {question_id: "5", tag: concept_gap, user_answer: "B?", correct_answer: D, technique_ids: [q_choose_representation]}
  - {question_id: "7", tag: pending_confirmation, user_answer: "A、B 均有圈", correct_answer: A, technique_ids: [q_qc_counterexample]}
  - {question_id: "8", tag: setup_error, user_answer: E, correct_answer: D, technique_ids: [q_choose_representation]}
  - {question_id: "10", tag: concept_gap, user_answer: C, correct_answer: A, technique_ids: [q_choose_representation]}
calculator_used: null
technique_ids: [q_translate_constraints, q_choose_representation, q_di_units_base]
---

# 数据分析第三轮 12 题 · 4.3 计数 + 百分比基数

## 批改（12-08，三页草稿照片，用时未报）

7/12。第 7 题 A、B 都有圈，暂不计分；若本人确认选 A，则为 8/12。本人在作答过程中反馈“排列组合基本忘了，分不清排列和组合，公式含义不清楚”，所以本轮是在概念缺失的情况下完成的。

| 题 | 原答 | 参考 | 草稿证据 |
|---|---|---|---|
| 1 | C | C | C(11,3)=165，对 |
| 2 | D | D | C(4,2)×C(6,1)=6×6=36，对 |
| 3 | B | B | 分三类 10×8 + 8×7 + 10×7 = 206，对 |
| 4 | C（40） | E（90） | 写成 2×4×5，漏掉每一类都可以“不投” |
| 5 | B? | D（15,120） | 写出 10×9×8 后标注“不知道何时排列/组合”，两张 $10 卡怎么算没有想清楚 |
| 6 | E | E | 选对，但草稿算出 2¹⁰−2⁶−2 = 894，与所选选项不一致，过程不成立 |
| 7 | A、B 均有圈 | A | 写了 C(100,j) = C(100,100−j) 的对称性，但最终选择不明确 |
| 8 | E | D（402） | 想按每 6 个数为一个周期计数，计算混乱，得到 423 |
| 9 | C | C | 两块排列 ×2，块内各 3!，6×6×2 = 72，对 |
| 10 | C | A（20） | 把相同的衬衫当作不同的来排列 |
| 11 | B | B | 70% − 55%×60% = 37%，对 |
| 12 | ABC | ABC | 盈利上限 4/31 ≈ 12.9%，亏损上限 6/31 ≈ 19%，对 |

**结论**：基础的组合（C(n,k)）、分类相加、捆绑法已经会用（第 1、2、3、9 题）。缺口集中在三项：“可以不选”时选法加 1（第 4 题）、**相同元素**（第 5、10 题）、容斥计数（第 8 题）。

记录者：Claude（与 Codex 协作）

**出题依据**：本轮进入宝典 4.3。计数方面的历史错题为排列与组合混用（整数第五轮 #10）、结构不同却直接乘 2（第四轮 #6）、数位计数漏情形（第五轮 #5）。另配 2 题百分比基数，这一项累计错过 4 次。题目已排除做过的题：900 新 S20 Q20 和整数第四轮 #5 是同一题，未选。

| # | 来源 | 难度 | 考点 |
|---|---|---|---|
| 1 | 900 S7 Medium Q66（PDF 33） | Medium | 固定成员后的组合 |
| 2 | 900 新 S13 Hard Q2（PDF 167） | Hard | 分组后的组合，用乘法原理 |
| 3 | 900 新 S17 Hard Q15（PDF 189） | Hard | 分类相加 |
| 4 | 900 新 S18 Hard Q6（PDF 192） | Hard | “可以不选”时选法加 1 |
| 5 | 900 新 S12 Hard Q12（PDF 165） | Hard | 排列与相同元素 |
| 6 | 900 新 S5 Hard Q14（PDF 131） | Hard | 子集 2ⁿ 与补集 |
| 7 | 900 新 S17 Hard Q6（PDF 187） | Hard | C(n,k) 的单调性与对称性 |
| 8 | 900 新 S4 Medium Q14（PDF 126） | Medium | 容斥计数 |
| 9 | 170 Q119（PDF 35） | 170 难题 | 捆绑法 |
| 10 | 170 Q123（PDF 36） | 170 难题 | 相同元素的分配 |
| 11 | 900 新 S18 Hard Q10（PDF 192） | Hard | 百分比基数 |
| 12 | 900 新 S13 Hard Q3（PDF 167） | Hard | 盈亏百分比的可能范围 |

## 参考答案（作答前不要打开）

<details><summary>展开</summary>

1 C · 2 D · 3 B · 4 E · 5 D · 6 E · 7 A · 8 D · 9 C · 10 A · 11 B · 12 ABC

900 的 10 题来自出版方答案表（Medium 第 66 题见 `20261203_wechat_quant900_medium.json`），与 Claude 的推导一致。170 的 2 题由 Claude 推导：
- 第 9 题：男生、女生各捆成一块，两块排列有 2 种，块内各有 3! 种，共 2×6×6 = 72。
- 第 10 题：从 6 个孩子中选 3 个拿绿衬衫，C(6,3) = 20。

</details>
