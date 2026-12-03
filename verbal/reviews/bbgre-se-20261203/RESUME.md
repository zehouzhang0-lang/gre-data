# BBGRE 六选二复盘：原批次及晚间增补已完成

更新于 2026-12-04（Asia/Kuala_Lumpur）；数据范围仍是用户 12 月 3 日完成练习后的错题。原 261 条和新增 18 条均已读取、整理并校验，共 279 条历史记录、278 道不同题目。ChatGPT 手机定时任务尚待登录后创建。

## 最终交付

- BBGRE-六选二错题复盘-20261203.md：中文主文档。
- BBGRE-六选二错题复盘-20261203.html：离线阅读版，可展开、收起或打印。
- 难度 2/3/4/5 记录数：53/131/61/34；完整题卡 279；A–F 选项辨析 1,674。
- 183 条有个人文字笔记，156 条有已选错因；187 个非空个人文字字段和 159 个非空改进方案字段逐字校验通过。
- 原笔记保留原文；站点改进方案另列，不冒充用户亲写。未新增训练、分数、技巧掌握证据或平台事件。

## 固定范围与原始资料

原清单 snapshot-20261203.txt 有 261 个唯一键，SHA-256：51d2aaf5b982a5bbf47e23a6411a26cad4c2ec0ea70572fb817f8482e5cac6be。

增补清单 snapshot-addendum-20261203.txt 有 18 个唯一键，SHA-256：637ec6d69cfa5a3f0c1dbc610ae6aa4a0faa5aac97b7f9a16a43d738dff51363。

| 原始文件 | 固定编号 | 数量 |
| --- | --- | ---: |
| page1-raw.json | SE-001–092 | 92 |
| page2-raw.json | SE-093–172 | 80 |
| page2b-raw.json | SE-173–183 | 11 |
| page3-raw.json | SE-184–261 | 78 |
| page4-addendum-raw.json | SE-262–279 | 18 |

两份清单共 279 个唯一记录键，与正式原始记录完全对应。SE-166 与 SE-262 的完整题干、顺序六项一致，按不同题目去重为 278 道；二者来源、错误日期、原选、次数和笔记均保留并关联，详见 audit-addendum.md。平台条目变更机制未知，不推断覆盖过程。

补录现场按每页 100 读取四页，共 334 条列表记录。原冻结键 260 个仍可见，旧 SE-166 不在本次实时列表；18 个新增合格键已全部纳入，不用新题填补旧题。

## 分析与校验

正式分析十份：001–032、033–062、063–092、093–137、138–152、153–172、173–202、203–232、233–261、262–279；由 build-document.py 显式列出。原九份分析、四份原始记录与原清单保持不变，历史 progress 文件不参与合并。

- build-document.py 校验冻结键、必需字段、A–F 顺序、原词、双选和个人记录对位。
- render-readable.py 生成不依赖外网资源的 HTML。
- verify-delivery.py 独立核对两份清单、题卡数、同题分组、HTML 锚点和内部链接、逐题个人字段保真及浏览器版本哈希。
- validation-report.json 和 delivery-check.json 显示完整范围通过，无缺记录或待编写题卡。结构通过不替代语义判断。
- visual-check.json 记录最终浏览器实际 DOM 核验：279 条记录、278 道题、准确难度统计；SE-166/262 关联正确；SE-262、279 展开后完整中文题干、A–F 六项表格与个人原文对位。未进行本次截图验收。

语义待复核仅原有两题：SE-021（词义等价未确证）、SE-153（排他证据不足）。保留站点答案，未擅自改键。其他强度、范围差异写在对应语义提醒中。

原审阅见 audit-document.md、audit-uncertainty.md、audit-final-samples.md、audit-late-samples.md、audit-root-samples.md。增补审阅见 audit-addendum.md、audit-addendum-262-270.md、validation-addendum-271-279.md 和 validation-addendum-262-270.json。增补分组审阅的原始文件名对应合并正式文件 review-262-279.json 的前九项与后九项。

## 浏览器与保存边界

仅通过 CUA 支持的公开 DOM 读取，未读 Cookie、隐藏状态或网站接口，未收集公开讨论。来源页“显示答案”已恢复关闭，并确认实际 input.checked=false。

个人中心未新增作答、保存、复盘标记、收藏或掌握记录。中间件存于本地忽略目录；正式归档依用户明确要求进入 verbal/reviews/bbgre-se-20261203/ 并同步 GRE 仓库。用户其他工作副本的未提交修改保持不动。

原批次云端提交为 b9d0dd29353caa990ff514ba07527ded7a988015。当前发布版本与哈希以 Git 历史和 archive-manifest.json 为准。本地预览服务仅用于检查，HTML 可直接离线打开。

## 手机知识点任务

用户选定每天马来西亚时间 20:00，后将接收端改为 ChatGPT 手机 App。旧 Codex heartbeat gre 已暂停，ChatGPT 网页未登录，因此原生任务尚未创建。自包含任务请求与 16 个有真实错题证据的知识点已保存在 daily-knowledge-request.md；下一步由用户登录对应 ChatGPT 账号后创建并核对任务卡及通知设置。
