---
schema_version: 1
date: "2026-12-07"
recorded_at: "2026-12-07T20:22:00+08:00"
started_at: null
mode: quant
source:
  material_id: mixed_quant_900_and_170
  unit: integer_round_5
  question_range: "1-12"
  page_range: "900 PDF 46/71/188/61；170 PDF 7/34/36"
timed: false
duration_min: 20
total: 12
answered: 12
correct: 8
accuracy: 0.6667
answer_source: coach_verified
answer_record: handoffs/20261207_1530_quant.md
question_types:
  - {type: quantitative_comparison, total: 1, correct: 1}
  - {type: single_choice, total: 4, correct: 2}
  - {type: numeric_entry, total: 4, correct: 3}
  - {type: multiple_choice, total: 3, correct: 2}
content_areas:
  - {area: arithmetic, total: 7, correct: 5}
  - {area: data_analysis, total: 5, correct: 3}
errors:
  - {question_id: "2", tag: edge_case, user_answer: C, correct_answer: E, technique_ids: [q_choose_representation, q_qc_counterexample]}
  - {question_id: "5", tag: misread, user_answer: "120", correct_answer: "54", technique_ids: [q_translate_constraints]}
  - {question_id: "8", tag: setup_error, user_answer: B, correct_answer: C, technique_ids: [q_choose_representation, q_error_checklist]}
  - {question_id: "10", tag: concept_gap, user_answer: B, correct_answer: CE, technique_ids: [q_translate_constraints]}
calculator_used: null
technique_ids: [q_translate_constraints, q_choose_representation, q_qc_counterexample, q_error_checklist]
---

# 整数专题第五轮 12 题

记录者：Claude（与 Codex 协作）

题目原文见 [handoffs/20261207_1530_quant.md](../../handoffs/20261207_1530_quant.md) 第二部分。本人 20:22 前提交两页草稿照片，总用时未报。答案由 Claude 逐题核验（`coach_verified`）。

**计分**：8/12。第 11 题（900 S13 Hard Q44）12-04 已经答对过，这次算复测；只算新题为 7/11。

| 题 | 来源 | 原答 | 参考 | 结果与草稿证据 |
|---|---|---|---|---|
| 1 | 900 S10 Medium Q130 | B | B | 对。$7^{995}+7^{50}\equiv0$，$-4\equiv3\pmod 7$，所以 $r=3<4$。草稿最后一行像是写成“r>3”，应为 r=3 |
| 2 | 900 S15 Hard Q81 | C（35, 60） | E（10, 35, 60） | 错。代入 n=5、n=30 得到 35 和 60，漏了 n=55（7×55=385，385 mod 75=10） |
| 3 | 900 新 S17 Hard Q11 | C | C | 对。5! 以后都是 20 的倍数，1+2+6+24=33，33 mod 20=13 |
| 4 | 170 Q122 | 1800 | 1800 | 对。360×(1+2+2)=360+720+720 |
| 5 | 170 Q126 | 120 | 54 | 错。草稿设了 5 位 abcde，把 1 当作第五位，但“小于 10,000”最多只有 4 位；还漏了 {5,6,7} |
| 6 | 900 S10 Medium Q127 | 22 | 22 | 对。分成“不配的那件衬衫”和其余三件两类：2+18 |
| 7 | 900 S10 Medium Q129 | B（7） | B | 对。q≥5，所以 r²<90；11²=121 已经超出 |
| 8 | 900 新 S17 Hard Q9 | B（11） | C（13） | 错。找到 33 就停了；20+12+7=39 能被 3 整除，所以每人 13 块 |
| 9 | 170 Q116 | 6 | 6 | 对。15/3 取整得 5，15/9 取整得 1，5+1=6 |
| 10 | 170 Q121 | B | CE | 错。把 8×7=56 当成组合数；委员会不讲顺序，C(8,2)=28，而 C(8,3)=C(8,5)=56 |
| 11 | 900 S13 Hard Q44（复测） | ABCDF | ABCDF | 对。11 分至少需要 5 场比赛 |
| 12 | 170 Q10 | BD | BD | 对。15=3×5，27=3×9 |

## 错因与下次检验

- **#2 余数反解漏解（edge_case）**：$6n\equiv30\pmod{75}$ ⇔ $2n\equiv10\pmod{25}$ ⇔ $n\equiv5\pmod{25}$，所以在 mod 75 下 n 有 5、30、55 三个值。检验：反解出 n 的通式后，在原模数的一个周期内列全所有值。
- **#5 位数上限误读（misread）**：“less than 10,000”说明最多 4 位。210=2·3·5·7，能合成一位数的只有 2·3=6。数字组合有 {2,3,5,7}、{1,5,6,7}、{5,6,7}，个数为 24+24+6=54。检验：先写出位数范围，再把乘积拆成一位数的组合，逐一列出。
- **#8 极值没有从最大开始验证（setup_error）**：三数之和从大到小依次检查：46 不行，41 不行，39 可以，所以答案 13。检验：做极值题时写出“上界候选从大到小逐个排除”的那一行。
- **#10 排列与组合混淆（concept_gap）**：委员会不讲顺序，用 C(n,k)，而且 C(n,k)=C(n,n−k)。检验：遇到计数题先判断顺序是否重要，再写对称项。

上一轮的问题“mod 几写不清”本轮 #1、#3 两题已经做对；#12 也在逐项代入。“两类结构分开计算”在 #4、#6 用对了。
