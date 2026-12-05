---
schema_version: 1
date: "2026-12-05"
recorded_at: "2026-12-05T16:06:04+08:00"
started_at: null
mode: quant
source:
  material_id: quant_full_score_guide
  unit: "3.1 直线和角 · 综合训练"
  question_range: "1-4"
  page_range: "131-132"
timed: null
duration_min: null
total: 4
answered: 4
correct: 3
accuracy: 0.75
answer_source: publisher
question_types:
  - {type: quantitative_comparison, total: 1, correct: 0}
  - {type: single_choice, total: 2, correct: 2}
  - {type: numeric_entry, total: 1, correct: 1}
content_areas:
  - {area: geometry, total: 4, correct: 3}
errors:
  - {question_id: "1", tag: edge_case, user_answer: A, correct_answer: D, cause_status: partial_evidence, technique_ids: [q_qc_counterexample, q_translate_constraints]}
calculator_used: null
technique_ids: [q_qc_counterexample, q_translate_constraints]
---

# 直线和角 · 综合训练 1–4

聊天原答为 `AB17.5C`，按“QC、单选、数值填空、单选”的顺序读为 A、B、17.5、C。本人评价“这些很简单，快速过掉”。未报告用时，也未提供草稿。原书参考顺序为 D、B、17.5、C。未发现本组对应的平台作答事件。

| 原题号 | 知识点 | 原答 | 参考 | 决定性依据 |
|---|---|---|---|---|
| 1 | QC，图示条件与对顶角 | A | D | 上交点给出 $y=75$；下方直线的方向可变，$x$ 可小于或大于 $y$。 |
| 2 | 到三个不共线点等距的点集 | B | B | 两条边的垂直平分线唯一的交点是三角形外心。 |
| 3 | 平行线被截，内错角 | 17.5 | 17.5 | $2y=35$。 |
| 4 | 平行线被截，补角 | C | C（75） | $s+t=180$ 且 $s=t+30$。 |

## 快速核对

**1．完整题意。** 图中截线与两条直线相交。上交点右上角为 $75^\circ$，左下角为 $y^\circ$；下交点右下角为 $x^\circ$。比较数量 A（$x$）与数量 B（$y$）。

| 选项 | 含义与判断 |
|---|---|
| A | $x>y$。若下方直线转到使 $x=60$ 的位置，此关系不成立。 |
| B | $y>x$。若两条线平行，则 $x=105$，此关系不成立。 |
| C | 两个量相等。上面两个构形均能排除“必然相等”。 |
| D | 给定信息不足以确定大小。$y$ 始终是 75，题干未固定下方直线的方向，因此选择 D。 |

**错因证据与复测。** 原答 A 只覆盖其中一种构形。是否根据外观看成平行，尚无个人演算可核实。下次找带图的 Hard 数量比较，先标明文中或图中已给的约束，固定那些条件，改变一个未确定量，构造两种不同的比较结果。

**2．完整题意。** 平面中有点 $P,Q,R$，且 $R$ 不在直线 $PQ$ 上。该平面内与三点距离均相等的点组成怎样的集合？两条边的垂直平分线相交于一点，且该点满足全部等距条件。

| 选项 | 含义与判断 |
|---|---|
| A | 空集。垂直平分线有交点，排除。 |
| B | 只有一个点。三点不共线，交点唯一，选择。 |
| C | 恰有两个点。第二个公共交点不存在。 |
| D | 一条直线。只要求到两个定点等距时才得到整条垂直平分线。 |
| E | 一个圆。所求为到三个定点等距的点集，不满足这个描述。 |

**3．完整题意。** 已知图中 $k\parallel m$，截线与两平行线所成的内错角分别是 $(2y)^\circ$、$35^\circ$，求 $y$。由内错角相等得 $y=35/2=17.5$。

**4．完整题意。** 图中 $m\parallel k$ 且 $s=t+30$。$s^\circ$ 位于上交点左上方，$t^\circ$ 位于下交点右上方。求 $t$。由对顶角和同旁内角互补可知 $s+t=180$，所以 $2t+30=180$。

| 选项 | 含义与判断 |
|---|---|
| A　30 | 若 $t=30$，则两角之和为 90。 |
| B　60 | 若 $t=60$，则两角之和为 150。 |
| C　75 | 若 $t=75$，则 $s=105$，和为 180，选择。 |
| D　80 | 若 $t=80$，则两角之和为 190。 |
| E　105 | 若 $t=105$，则两角之和为 240。 |
