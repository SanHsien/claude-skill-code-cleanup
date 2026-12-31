# 分岔登記表（Divergence Registry）

本表與 `tools/check_divergence.py` 機械核對；凡自基準 commit 起修改或刪除之上游持有檔案皆須登記。

| 上游檔案 | 上游原狀 | 本 fork 狀態 | 為什麼分岔 | 跟進上游時怎麼處理 |
| --- | --- | --- | --- | --- |
| `.gitignore` | 無 fork 維護報告忽略項 | 末尾附加 `# Fork maintenance` 區塊 | 忽略本 fork 的 pytest/ruff 快取與自動報告 | merge 時保留 `# Fork maintenance` 區塊 |
| `README.md` | 無 fork 維護聲明 | 頂部附加 fork 來源聲明與英文鏡像連結 | 標明 fork 來源與維護範圍 | merge 時保留頂部聲明 |
| `.github/workflows/provider-portability.yml` | push／PR 觸發 3 OS × 2 Python 矩陣 | 改為僅 `workflow_dispatch` | 依艦隊 Windows-only 政策，由 `ci.yml` 跑 Windows 完整驗證 | merge 時保留 `workflow_dispatch`，將新增測試步驟併入 `ci.yml` |
