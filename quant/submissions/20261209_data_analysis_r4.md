---
schema_version: 1
date: "2026-12-09"
recorded_at: "2026-12-09T21:30:00+08:00"
started_at: null
mode: quant
source:
  material_id: quant_900 + quant_170_hard_4_0
  unit: data_analysis_round_4
  question_range: "1-12"
  page_range: null
timed: null
duration_min: null
total: 12
answered: 11
correct: 7
accuracy: 0.583
answer_source: publisher_and_coach
answer_record: materials/answer-sources/20261203_wechat_quant900_supplement.json
question_types: []
content_areas: []
errors: []
calculator_used: null
---

# 数据分析第四轮 12 题（4.3 计数巩固 + 4.4 概率）

记录者：Claude（与 Codex 协作）

主题：第三轮暴露的计数缺口（“每个元素选或不选”、相同元素、补集），以及由计数进入概率（组合/组合、至少一个、独立事件、概率范围）。900 题答案来自答案库；170 题由 Claude 推导，标 coach_verified。

| # | 来源 | 难度 | 考点 | 参考答案 |
|---|---|---|---|---|
| 1 | 900 新 S19 Q5（PDF 195–196） | Hard | 子集：多出的元素各自“选或不选” | C（6） |
| 2 | 170 Q124（PDF 36） | Hard | 相同元素：数位和为 2 | E（231），coach_verified |
| 3 | 170 Q26（PDF 12） | Hard | 组合求概率 | B（1/35），coach_verified |
| 4 | 900 新 S6 Q12（PDF 135–136） | Hard | 组合/组合 | A（4/165） |
| 5 | 900 新 S11 Q13（PDF 161） | Hard | 指定两人都被选中 | 1560/9900 = 26/165 |
| 6 | 900 新 S17 Q16（PDF 189） | Hard | 至少一个 = 1 − 一个都没有 | B（5/6） |
| 7 | 900 新 S15 Q16（PDF 179） | Hard | 独立事件 + 至少一个 | C（4） |
| 8 | 900 新 S10 Q18（PDF 157–158） | Hard | 二项：至少 2 次 | E（81/125） |
| 9 | 900 新 S20 Q13（PDF 202–203） | Hard | 二项：C(5,k)/32 | AB |
| 10 | 900 新 S19 Q13（PDF 197） | Hard | 计数求概率：首位与末位 | E（0.20） |
| 11 | 170 Q38（PDF 16） | Hard | 独立事件“恰好一个” QC | B，coach_verified |
| 12 | 170 Q68（PDF 23–24） | Hard | 并集概率的范围 | BC，coach_verified |

## 批改（12-09，两页草稿照片，第 1–9 题；第 10–12 题未做，用时未报）

| # | 原答 | 参考 | 草稿证据 |
|---|---|---|---|
| 1 | C | C | 对。列出 M 的 6 种情况，并写出 2ⁿ−2 的思路 |
| 2 | 未定（231+22?） | E（231） | 把“小于 10²¹”当成 22 位。实际最多 21 位：一个 2 有 21 种，两个 1 有 C(21,2)=210 种 |
| 3 | B | B | 对。3/7 × 2/6 × 1/5 = 1/35（逐次抽取法） |
| 4 | C? | A | 已算出 16/100 × 15/99 = 4/165，但圈了 C，选项没对上算出来的值 |
| 5 | 26/165 | 26/165 | 对。40/100 × 39/99 |
| 6 | B | B | 对。1 − (6/10 × 5/9 × 4/8) = 1 − 1/6 |
| 7 | C（4） | C | 对。1 − 0.3ⁿ > 0.99 ⇒ 0.3ⁿ < 0.01，0.3⁴ = 0.0081 |
| 8 | 未答 | E | 写成 0.6×0.5+…，不会算“恰好 2 次” |
| 9 | 只判断 A | AB | A 用 5 × (1/2)⁵ 判断正确；B、C 未判断 |

已答的 7 题对 5 题。errors 如下（补记，未改 front matter 的 total）：

- {question_id: "2", tag: misread, user_answer: "231+22?", correct_answer: E}
- {question_id: "4", tag: misread, user_answer: "C?", correct_answer: A}
- {question_id: "8", tag: concept_gap, user_answer: null, correct_answer: E}
- {question_id: "9", tag: concept_gap, user_answer: "A", correct_answer: AB}

## 补交第 10–12 题（12-10，一页草稿）

| # | 原答 | 参考 | 草稿证据 |
|---|---|---|---|
| 10 | E | E | 对。450 个数中，首位为 1、2、3 且末位为 4、5、6 的有 3 × 10 × 3 = 90 个，90/450 = 1/5 |
| 11 | C | B | 把“either … or …, but not both”（恰好一个，r+s−2rs）当成“至少一个”（r+s−rs） |
| 12 | BC | BC | 对。P(A∪B) = 1/2 + 1/3 − P(A∩B)，且 0 ≤ P(A∩B) ≤ 1/3，所以范围是 [1/2, 5/6] |

- {question_id: "11", tag: misread, user_answer: C, correct_answer: B}

**全轮 7/12**（对 1、3、5、6、7、10、12），用时未报。
