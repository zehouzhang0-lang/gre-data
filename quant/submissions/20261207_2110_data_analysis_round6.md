---
schema_version: 1
date: "2026-12-07"
recorded_at: "2026-12-07T21:10:00+08:00"
started_at: null
mode: quant
source:
  material_id: mixed_quant_900_and_170
  unit: data_analysis_round_6
  question_range: "1-12"
  page_range: "900 PDF 128/155/159/168/174/178-179/184；170 PDF 12-13/21"
timed: null
duration_min: null
total: 12
answered: 9
correct: 6
accuracy: 0.5
answer_source: publisher_and_coach
answer_record: materials/answer-sources/20261203_wechat_quant900_supplement.json
question_types:
  - {type: quantitative_comparison, total: 4, correct: 1}
  - {type: numeric_entry, total: 3, correct: 1}
  - {type: multiple_choice, total: 4, correct: 3}
  - {type: single_choice, total: 1, correct: 1}
content_areas:
  - {area: data_analysis, total: 10, correct: 5}
  - {area: arithmetic, total: 2, correct: 1}
errors:
  - {question_id: "1", tag: concept_gap, user_answer: null, correct_answer: D, technique_ids: [q_choose_representation]}
  - {question_id: "2", tag: edge_case, user_answer: "15", correct_answer: "27", technique_ids: [q_qc_counterexample]}
  - {question_id: "4", tag: edge_case, user_answer: B, correct_answer: D, technique_ids: [q_qc_counterexample]}
  - {question_id: "7", tag: misread, user_answer: "35", correct_answer: "74", technique_ids: [q_translate_constraints, q_error_checklist]}
  - {question_id: "10", tag: edge_case, user_answer: null, correct_answer: D, technique_ids: [q_qc_counterexample]}
  - {question_id: "12", tag: misread, user_answer: null, correct_answer: C, technique_ids: [q_di_units_base]}
calculator_used: null
technique_ids: [q_qc_counterexample, q_choose_representation, q_di_units_base]
---

# 第六轮 12 题 · 统计专项 + 高频错因

## 批改（2026-12-07 21:53，依据两页草稿照片，用时未报）

6/12。答对 3、5、6、8、9、11。

| 题 | 原答 | 参考 | 草稿证据与偏离点 |
|---|---|---|---|
| 1 | 未答（“无思路”） | D | 列出 80 元的 n 本和 40 元的若干本后停住。不会用“两值数据 SD = 差 × √(p(1−p))” |
| 2 | 15 | 27 | 只考虑了 x 落在中间（中位数为 (15+x)/2）这一种情况，并自问“其余思路？”。x≥17 时中位数为 16，得 x=27 |
| 4 | B | D | 默认平方后数会变大。a、b、c 都小于 1 时，平方后反而变小 |
| 7 | 35 | 74 | 右侧已经算出 Tmin=44、Tmax=74，却标注“不合”，又把另一情形中 R 的极差 35 当作答案 |
| 10 | 未答（“无好思路”） | D | 已推出 boys 平均 = 74.4 − 1.2x/y，最后一步没有看出 x/y 未知 |
| 11 | 36% | 36% | 对。先写了 26，后改为 36 |
| 12 | 未答（“无思路”） | C | 把 R 的 12% 读成 1.2（相当于增长 20%），算出 1.26；A、B 没有判断 |

**本轮主要模式**：4 道错题（2、4、7、10）都是同一个问题——**只看一种情形就下结论，或者把正确的情形排除掉**。这是 edge_case 的延续。

---

# 出题原文索引

记录者：Claude（与 Codex 协作）

**出题依据**：宝典 4.2 第 1 批错在区间极差、SD 的线性变换；历史错因中最多的是 setup_error 和 edge_case（QC 极端情形），其次是 percent_base。本轮集中考这几项：极差与极值构造 4 题、SD 3 题、百分位数 1 题、加权平均与均值/中位数 2 题、百分比基数 2 题。全部是此前未做过的题（已对照 `quant/submissions/` 核查；但 Codex 整数专题前三轮的题号无记录，170 题库可能有重复）。

| # | 来源 | 难度 | 考点 | 题型 |
|---|---|---|---|---|
| 1 | 900 新 S5 Q1（PDF 128） | Hard | 两值数据的 SD 反推比例 | QC |
| 2 | 900 新 S5 Q4（PDF 128） | Hard | 均值 = 中位数，求 x 最大值 | 填空 |
| 3 | 900 新 S10 Q9（PDF 155） | Hard | SD 的平移与缩放 | 多选 |
| 4 | 900 新 S16 Q16（PDF 184） | Medium | SD：数与其平方 | QC |
| 5 | 900 新 S13 Q7（PDF 168） | Hard | 中位数 = Q3 时的百分位数 | QC |
| 6 | 900 新 S14 Q13（PDF 174） | Hard | 中位数的可能值 | 多选 |
| 7 | 900 新 S15 Q15（PDF 178–179） | Hard | 加一个数后极差的变化 | 填空 |
| 8 | 170 Q27（PDF 12–13） | 170 难题 | 两组合并后的极差：哪些条件充分 | 多选 |
| 9 | 170 Q58（PDF 21） | 170 难题 | 中位数固定时求平均数最小值 | 单选 |
| 10 | 900 新 S11 Q2（PDF 159） | Hard | 加权平均 | QC |
| 11 | 900 新 S11 Q4（PDF 159） | Hard | 连续变化的百分比基数 | 填空 |
| 12 | 170 Q60（PDF 21） | 170 难题 | 两年百分比变化的复合 | 多选 |

## 参考答案（本人作答前不要打开）

<details><summary>展开</summary>

1 D · 2 27 · 3 AC · 4 D · 5 C · 6 BF · 7 74 · 8 A · 9 C（6） · 10 D · 11 36% · 12 C

900 的 9 题来自出版方答案表（`wechat_quant900_new25_20261203`），与 Claude 的独立推导一致。170 的 3 题没有答案表，由 Claude 推导（`coach_verified`）：
- 第 8 题：最高的男生就是全班最高者 M；全班最矮者是 min(M−15.4, M−5.8−13.2) = M−19，所以极差为 19，A 充分；B、C 都不充分。
- 第 9 题：最小的 10 个数取 1，第 11 到 20 个数取 10，最大的一个是 16，总和 126，126/21 = 6。
- 第 12 题：A 缺少基数，不一定成立；B 为 0.93×0.85 = 0.7905，下降 20.95%，不是 22%；C 为 1.05×1.12 = 1.176，增长大于 17%。

</details>
