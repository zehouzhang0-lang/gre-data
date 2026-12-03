# 本批六选二复盘校验规则

本文件是本地整理辅助说明，不是训练记录，不写入学习事件、分数或 mastery。

## 冻结清单核对

- `snapshot-20261203.txt`：261 个键，261 个唯一键；均符合 `^[0-9a-f]{8}$`。
- 清单三行分别对应原冻结批次，不根据后来实时页面的顺序重新编号。
- 交接记录的难度目标数为：2 级 47、3 级 131、4 级 54、5 级 29，总计 261。冻结键文本本身不包含难度，必须从实际读取的题目核实这些分布，不能用目标值补造。
- 给冻结清单的第 i 个键分配本地编号 `SE-{i:03d}`；此编号不是站点题号。正文按 `difficulty`、再按 `snapshot_order` 排序，本地编号仍不改变。
- 最终检查集合严格相等：`frozen_keys = completed_keys ∪ genuinely_missing_keys`，两者交集为空；完成题不得混入非冻结键，不得用新题补缺。

## 建议的中间 JSON

以下是本地中间格式，供生成文档使用；不扩展仓库学习数据 schema。原始读取与教练分析分开存储，避免模型摘要覆盖用户原话。

```json
{
  "format": "bbgre_se_local_review",
  "version": 1,
  "scope": {
    "snapshot_file": "snapshot-20261203.txt",
    "expected_count": 261,
    "expected_by_difficulty": {"2": 47, "3": 131, "4": 54, "5": 29},
    "timezone": "Asia/Kuala_Lumpur",
    "exclude_later_new_questions": true
  },
  "items": [
    {
      "key": "冻结键",
      "local_id": "SE-001",
      "snapshot_order": 1,
      "difficulty": 2,
      "status": "complete",
      "observed": {
        "captured_at": "含时区的ISO时间",
        "source_text": "页面显示的题源原文",
        "site_question_number": null,
        "short_locator": "必要的题干短定位",
        "wrong_time_text": "页面显示的错题时间原文",
        "duration_text": null,
        "wrong_count": null,
        "practice_count": null,
        "reviewed": null,
        "user_answer": ["A", "E"],
        "correct_answer": ["B", "E"],
        "answer_source": "publisher",
        "history_status": "current_display",
        "history_note": null,
        "options": [
          {"label": "A", "text": "原选项"},
          {"label": "B", "text": "原选项"},
          {"label": "C", "text": "原选项"},
          {"label": "D", "text": "原选项"},
          {"label": "E", "text": "原选项"},
          {"label": "F", "text": "原选项"}
        ],
        "user_notes": {
          "selected_causes": {"state": "present", "value": ["用户选中的错因原文"]},
          "improvement_plan": {"state": "empty", "value": ""},
          "process_review": {"state": "unavailable", "value": null},
          "difficulty_review": {"state": "empty", "value": ""},
          "new_method": {"state": "empty", "value": ""},
          "remaining_question": {"state": "empty", "value": ""},
          "supplementary_note": {"state": "present", "value": "实际填写的原文"}
        }
      },
      "analysis": {
        "question_translation": "完整中文题干，保留空格、否定、条件、范围及修饰关系",
        "signals": [{"text": "必要的关系词或提示词片段", "function": "本题所约束的逻辑方向"}],
        "whole_sentence_logic": "证据如何限定空格语义",
        "equivalent_pair": ["B", "E"],
        "equivalence_reason": "两个词分别代入后，主张及限定如何相同",
        "main_trap": "重点说明用户误选项为何失败；未知原选则不猜",
        "reasoning_gap": "由个人笔记和原选可支持的偏离；没有笔记时注明实际思路未知",
        "error_tags": ["option_trap"],
        "error_tag_basis": "用户自述或教练推断，明确区分",
        "option_explanations": [
          {
            "label": "A",
            "pos": "词性",
            "core_meaning": "核心义",
            "context_meaning": "本题语境义",
            "translation": "完整选项中文翻译",
            "connotation_collocation": "本题相关色彩和搭配；中性/无特殊限制也明确",
            "decision": "reject",
            "reasoning": "与具体句内证据相符或冲突之处",
            "meaning_source": "题目语境／实际核验的词典来源；未核验不声称已核验"
          }
        ],
        "technique_ids": ["v_se_dual_equivalence"],
        "next_action": "遮住答案→预测空格→分别代入→说明整句等价",
        "success_criterion": "独立选对两项，指出决定性证据，并排除原误选项"
      },
      "missing_fields": []
    }
  ]
}
```

示例里的 `option_explanations` 仅展示对象字段；真实合格条目必须恰有 A–F 六项。示例答案仅作格式演示，不可批量复制为各题作答。

## 自动校验要求

1. **名单与排序**：键唯一且属于冻结集合；`snapshot_order` 等于键在清单中的一基位置；`local_id` 唯一；难度只能为 2–5。最终按难度、冻结顺序排序。
2. **完整选项**：原选项与讲解数组均恰为六项，标签严格等于 `[A,B,C,D,E,F]`，顺序一致。每项英文、词性、核心义、语境义、翻译、理由及选择状态都非空。
3. **答案一致**：页面正确答案为两个不同的 A–F 标签；讲解中 `decision=select` 的集合与页面正确答案相同；`equivalent_pair` 相同。若教练认为答案有争议，另写疑点并标 `needs_review`，不静默修改站点答案。
4. **必要分析**：完整中文题干、关系/提示词、整体逻辑、等价理由、主要干扰、下一次动作与标准非空。每题包含 `v_se_dual_equivalence`。无明显关系词时可写“无显式连接词；证据为……”，不可虚构。
5. **用户原文**：保留所有非空 textarea.value 的字符、空格和换行；排除 `aria-hidden` 测量副本。只取用户选中的错因标签，不混入站点建议或公开讨论。文档对原文进行必要 Markdown 转义，但文本还原后应与存档完全相同。
6. **缺失与空白**：`empty` 表示确实读到空字段；`unavailable` 表示未读取到/无法确认，`value=null`。两者不得互换。次数、时长、题号未知使用 `null`，禁止用零或猜值填补。
7. **历史变化**：若站点重做覆盖了旧时间/原选，只保留当前可见值并注明历史覆盖；不凭冻结名单逆推旧答案。冻结键决定归属，实时日期不再独立决定纳入与否。
8. **覆盖统计**：分别计算有个人错因标签、至少一段个人文字、各文字栏非空、字段未读取到的题数。一个题多段笔记只在“有笔记题数”计一次；错因多标签统计须注明可重叠。
9. **完成状态**：`complete` 才计入完整复盘数；`needs_review`、`missing` 分列，不能靠填“待补充”通过必要字段校验。
10. **文档一致**：题卡锚点与中间 JSON 一一对应；每题只出现一次；题卡答案、用户原选、原笔记及难度与 JSON 相符；所有索引链接指向现存锚点。

自动校验只能验证结构与一致性，不能证明翻译忠实、语义准确或两句真正等价。需另做语义审核，尤其核对所有否定词、比较级、范围词、指代、让步与因果方向。

## 紧凑题卡模板

```markdown
<a id="se-001"></a>
### SE-001 · 短定位

难度 2｜题源：页面原文｜错误日期：页面值｜原选 A/E → 站点答案 B/E

**抓手**：关系词/提示词 → 空格语义预测。  
**逻辑**：一句话串起完整条件和结论。  
**等价对**：B word / E word——分别代入都表达……，共同保留……限定。  
**主要干扰**：原误选 A 虽有……义，但题干要求……，因此……。

**完整中文题干**：……____……。

**我的原记录**

- 已选错因：原标签；原标签。
- 改进方案：
  > 原话第一行
  > 原话第二行
- 做题回顾：原话。
- 理解的难点：原话。
- 掌握的新方法：原话。
- 仍有困惑之处：原话。
- 补充笔记：原话。

确实空白的栏可合并注明“其余个人文字栏为空”；读取不到的栏明确标“未能读取”，不写成没有笔记。

<details>
<summary>A–F 全选项辨析</summary>

| 项 | 词性·核心义 → 本题语境义／完整中文翻译 | 选择或排除依据 |
| --- | --- | --- |
| A word | … | … |
| B word ✓ | … | … |
| C word | … | … |
| D word | … | … |
| E word ✓ | … | … |
| F word | … | … |

</details>

**复练**：针对本题的具体动作。达标：独立选对两项＋指出证据＋说清两句等价＋排除原误选。`v_se_dual_equivalence`
```

个人文字原文较长时可独立折叠，但应保留明显入口；已选错因与主要个人提醒优先展示。跨题索引按“逻辑类型”和“个人错因标签”分列，不把教练归类伪装为用户自述。

## 交付前人工抽查

- 蛛网题：核对原选 A/E、站点答案 B/E，以及个人原备注「oscillate 摇摆 erratic不稳定不规则的，古怪的」；核对选中错因来自个人面板。
- 火星小旋风题：核对原选 B/C、站点答案 C/F。
- 每一难度至少抽一题、每种有内容的个人文字栏至少抽一例，与页面对位确认。
- 旧记录被覆盖、答案疑点、缺字段题逐一复核，不只抽查。
- 不导入、不同步、不修改站点作答/个人笔记/掌握状态；本地导出不计为完成复练。
