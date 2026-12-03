# BBGRE 六选二复盘归档 · 2026-12-03

261 道冻结错题全部完成。难度 2/3/4/5 分别为 47/131/54/29，包含 1,566 项选项辨析、169 道个人文字笔记、145 道已选错因。

- [打开 Markdown 主文档](BBGRE-六选二错题复盘-20261203.md)
- [离线 HTML 阅读版](BBGRE-六选二错题复盘-20261203.html)：下载后用浏览器打开，支持展开、收起和打印。
- [全部文件校验清单](archive-manifest.json)

本目录依据用户 2026-12-03“把所有记录推到云端仓库，方便异地抓取”的指令归档，完整保留原目录的 42 个文件及其字节。文档和 RESUME 中“本地保存、未提交推送”描述的是生成时状态；此 README 记录之后获得的云端同步授权。今日冻结清单之后新增题不在本批范围内。

## 内容与权威版本

四份 `page*-raw.json` 保存 261 道原始读取记录；九份正式分析文件为 `review-001-032.json`、`review-033-062.json`、`review-063-092.json`、`review-093-137.json`、`review-138-152.json`、`review-153-172.json`、`review-173-202.json`、`review-203-232.json`、`review-233-261.json`。另有冻结清单、审计报告、校验报告和历史辅助文件。

**以九份正式分析 JSON 和已交付文档为准。** `build-review-*.py`、局部 `review-001-016.json` 与 `*-progress.json` 是编写过程的历史记录，部分尚保留审计前内容，不应重新执行或覆盖正式分析。`build-document.py` 明确列出九份正式 JSON，并据此汇编 Markdown；`render-readable.py` 生成 HTML；`verify-delivery.py` 核对完整性与原文保真。重新构建会更新产物，应另行核对新版本及浏览器校验哈希。

SE-021 与 SE-153 保留待复核标记；没有把站点答案冒充 ETS 官方认证。归档不会新增作答、能力分数、掌握状态或平台事件。

## 异地获取

在 GRE 仓库的干净 main 工作副本执行 `git pull --ff-only origin main`，然后打开本目录 HTML。已有改动时先保留现场，不要用 reset 覆盖。

本目录 `.gitattributes` 禁止换行自动转换，以保留文件哈希；`archive-manifest.json` 记录全部 42 个原文件的字节数与 SHA-256。文件不依赖本机预览服务器即可读取。
