---
schema_version: 1
date: "2026-12-08"
recorded_at: "2026-12-08T00:00:00+08:00"
started_at: null
mode: quant
source:
  material_id: mixed_quant_900_and_170
  unit: data_analysis_round_2
  question_range: "1-12"
  page_range: "900 PDF 134/165-166/172/176/179/184；170 PDF 10/42"
timed: null
duration_min: null
total: 12
answered: 12
correct: 10
accuracy: 0.8333
answer_source: publisher_and_coach
answer_record: materials/answer-sources/20261203_wechat_quant900_supplement.json
question_types:
  - {type: multiple_choice, total: 3, correct: 1}
  - {type: single_choice, total: 3, correct: 3}
  - {type: quantitative_comparison, total: 5, correct: 5}
  - {type: numeric_entry, total: 1, correct: 1}
content_areas:
  - {area: data_analysis, total: 12, correct: 10}
errors:
  - {question_id: "1", tag: misread, user_answer: CD, correct_answer: ACEG, technique_ids: [q_translate_constraints]}
  - {question_id: "3", tag: edge_case, user_answer: BC, correct_answer: BCD, technique_ids: [q_qc_counterexample]}
calculator_used: null
technique_ids: [q_qc_counterexample, q_translate_constraints, q_di_units_base]
---

# 数据分析第二轮 12 题

## 批改进度（12-08，第一批两页草稿照片，只含第 1、2、3、11、12 题）

第 4–10 题的草稿尚未收到，待补。已收到的 5 题中答对 3 题，即第 2、11、12 题。

| 题 | 原答 | 参考 | 草稿证据与偏离点 |
|---|---|---|---|
| 1 | CD | ACEG | 把“中位数是整数”误读为“中位数等于 x”，列出 (x+7)/2 = x、(5+7)/2 = x = 6 等式子。本人在草稿上自己标了“思路有误”。x=6 时中位数为 6.5，不是整数 |
| 2 | BCD | BCD | 对。构造出最大值 44（1,1,1,1,6,6,6,6,44），用 74/9 > 8 排除 46 |
| 3 | BC | BCD | 已写出 5/3 ≤ (4+x₂)/3 ≤ 7/3，但只取了两个端点，漏掉 x₂=2 时的平均数 2 |
| 11 | C | C | 对，100 − 75 = 25。本人提问：重叠问题怎样快速判断范围 |
| 12 | A | A | 对。21 × 1.2 = 25.2，1.2 × 42 = 50.4 |

错因：#1 为 misread（把所求读错）；#3 为 edge_case（区间内的整数没有列全）。

### 第二批（第 4–10 题，一页草稿）：7/7

| 题 | 原答 | 参考 | 草稿证据 |
|---|---|---|---|
| 4 | B | B | 中位数 +400，均值 +240，400−240=160 |
| 5 | D | D | 答对，但本人写明“只是感觉，判断不了”，**不算推理通过** |
| 6 | D | D | 草稿无过程，推理待验证 |
| 7 | C | C | 1.12×50=56，56−9=47，47/50=0.94 |
| 8 | D | D | 列出 (0.2x+0.6y)/(x+2y)，未写出 20% 到 30% 的范围 |
| 9 | 40% | 40% | 24% = 60% × C，C=40% |
| 10 | D | D | 未满 35 岁的占 40%，交集 ≤ 40%，且可以为 0 |

**全轮 10/12，用时未报。** 和数据分析第一轮（6/12）相比，QC 的 5 题全对；但第 5、6 题靠直觉作答，下次要求写出两组反例。第 1 题读错所求，第 3 题漏列中间值。

---

## 题目索引

记录者：Claude（与 Codex 协作）

按本人 12-08 的要求，轮次改为在当前大章节内编号。数据分析第一轮见 [20261207_2110_data_analysis_round6](20261207_2110_data_analysis_round6.md)。

**出题依据**：第一轮 6 道错题中有 4 道属于“只看一种情形”。本轮 12 题全部要求分情形、检验两端，或判断条件是否足以确定答案。具体覆盖：中位数分情形 2 题、极值构造 2 题、均值与中位数联动 1 题、合并 SD 与正态 SD 2 题、记录错误后的均值 1 题、加权百分比 1 题、百分比基数 1 题、集合重叠的范围 2 题。

| # | 来源 | 难度 | 考点 | 题型 |
|---|---|---|---|---|
| 1 | 900 新 S15 Q20（PDF 179） | Hard | 含 x 的中位数分情形 | 多选 |
| 2 | 900 新 S14 Q3（PDF 172） | Hard | 中位数、均值固定时最大数的范围 | 多选（原题无 Indicate all，答案为多项） |
| 3 | 900 新 S15 Q5（PDF 176） | Hard | 极差与最小值固定时均值的可能值 | 多选 |
| 4 | 900 新 S15 Q17（PDF 179） | Hard | 加薪后中位数与均值的变化 | 单选 |
| 5 | 900 新 S12 Q16（PDF 165–166） | Hard | 两组合并后的 SD | QC |
| 6 | 900 新 S6 Q4（PDF 134） | Hard | 正态分布的尾部概率与 SD | QC |
| 7 | 170 Q16（PDF 10） | 170 难题 | 修正一个记录错误后的均值 | QC |
| 8 | 170 Q151（PDF 42） | 170 难题 | 加权的百分比降幅 | QC |
| 9 | 900 新 S15 Q4（PDF 176） | Hard | 百分比基数 | 填空 |
| 10 | 900 新 S6 Q2（PDF 134） | Hard | 两集合交集的范围 | QC |
| 11 | 900 新 S14 Q4（PDF 172） | Hard | 两集合并集最小时补集最大 | 单选 |
| 12 | 900 新 S16 Q18（PDF 184） | Medium | 等差数列中位数求最大项 | 单选 |

## 参考答案（本人作答前不要打开）

<details><summary>展开</summary>

1 ACEG · 2 BCD · 3 BCD · 4 B · 5 D · 6 D · 7 C · 8 D · 9 40% · 10 D · 11 C · 12 A

900 的 9 题来自出版方答案表，与 Claude 的推导一致。170 的 2 题由 Claude 推导：
- 第 7 题：1.12 − 9/50 = 0.94，选 C。
- 第 8 题：降幅为 (0.2T + 0.6B)/(T + 2B)，介于 20% 和 30% 之间，随价格比例变化，选 D。

</details>
