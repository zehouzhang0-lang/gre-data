---
schema_version: 1
date: "2026-12-10"
recorded_at: "2026-12-10T10:00:00+08:00"
started_at: null
mode: quant
source:
  material_id: quant_900 + quant_170_hard_4_0
  unit: data_analysis_round_5
  question_range: "1-12"
  page_range: null
timed: null
duration_min: 20
total: 12
answered: 12
correct: 8
accuracy: 0.667
answer_source: publisher_and_coach
answer_record: materials/answer-sources/20261203_wechat_quant900_supplement.json
question_types: []
content_areas: []
errors: []
calculator_used: null
---

# 数据分析第五轮 12 题（4.4 概率 + 4.5 分布与百分位）

记录者：Claude（与 Codex 协作）

主题：独立事件（乘法、“都不”、由交集推单个概率的范围）、不放回抽取、条件概率；正态分布与百分位、z 分数；带 0 到 1 陷阱的 SD 比较（失误清单第三类）。900 题答案来自答案库；170 题由 Claude 推导，标 coach_verified。“恰好 k 次”的复测题库中没有新题，留在待复测表。

| # | 来源 | 难度 | 考点 | 参考答案 |
|---|---|---|---|---|
| 1 | 170 Q114（PDF 34） | Hard | 独立抽取，概率相乘 | B（3/5），coach_verified |
| 2 | 900 新 S8 Q20（PDF 148） | Hard | 独立事件“都不发生” | C（0.28） |
| 3 | 170 Q112（PDF 34） | Hard | 由 P(A∩B) 推 P(A) 下界 QC | A，coach_verified |
| 4 | 170 Q75（PDF 25） | Hard | 同上，多选 | CDE，coach_verified |
| 5 | 170 Q167（PDF 45） | Hard | 不放回、同组 | A（2/7），coach_verified |
| 6 | 900 新 S18 Q19（PDF 194） | Hard | 条件概率反推个数 | C |
| 7 | 900 新 S4 Q15（PDF 126） | Medium | z 分数 | 11/6 |
| 8 | 170 Q17（PDF 10） | Hard | 正态分布的百分位不等距 | B，coach_verified |
| 9 | 900 新 S6 Q4（PDF 134） | Hard | 正态分布：均值未知 | D |
| 10 | 900 新 S12 Q5（PDF 163–164） | Hard | 百分位 QC | D |
| 11 | 170 Q165（PDF 45） | Hard | 百分位 QC | D，coach_verified |
| 12 | 900 新 S20 Q14（PDF 203） | Hard | SD 比较，0 到 1 的平方变小 | D |

## 批改第 8–12 题（12-10，一页草稿；第 1–7 题待交，用时未报）

第 8–11 题在讲解正态分布和百分位之后作答。

| # | 原答 | 参考 | 草稿证据 |
|---|---|---|---|
| 8 | A | B | 画出了右侧的 650、850，但没用上“越往外越稀，同样的百分点要走更远”。z60≈0.25、z75≈0.67、z90≈1.28，第 75 百分位约 732 |
| 9 | D | D | 对。画了两条分布，均值未知 |
| 10 | D | D | 对。n ≤ 86，与 79 的大小不定 |
| 11 | D | D | 对。62 到 74 之间的数据量未知 |
| 12 | B | D | 默认平方后变大。a、b、c 都在 0 到 1 之间时，平方后数据更集中，A 更大；都大于 1 时 B 更大 |

- {question_id: "8", tag: concept_gap, user_answer: A, correct_answer: B}
- {question_id: "12", tag: edge_case, user_answer: B, correct_answer: D}

## 批改第 1–7 题（12-10，一页草稿；全轮自报约 20 分钟）

| # | 原答 | 参考 | 草稿证据 |
|---|---|---|---|
| 1 | B | B | 对。逐个判断质数：4/5 × 3/4 = 3/5 |
| 2 | C | C | 对。0.7 × 0.4 = 0.28 |
| 3 | D | A | 写出 P(A)·P(B) = 0.6，没用上 P(B) ≤ 1，所以没推出 P(A) ≥ 0.6 |
| 4 | BCD | CDE | 同上：P(A) ≥ 1/2。B 的 1/4 会使 P(B) = 2；漏了端点 E（P(A) = 1，P(B) = 1/2） |
| 5 | A | A | 对。5/15 × 4/14 × 3 = 2/7 |
| 6 | C | C | 对。由 g(g−1)/(8·7) 得 g = 3，y = 5，4/7 |
| 7 | 11/6 | 11/6 | 对。7σ/6 = 7 ⇒ σ = 6，μ = 76，(87 − 76)/6 |

- {question_id: "3", tag: setup_error, user_answer: D, correct_answer: A}
- {question_id: "4", tag: edge_case, user_answer: BCD, correct_answer: CDE}

**全轮 8/12，自报约 20 分钟。**
