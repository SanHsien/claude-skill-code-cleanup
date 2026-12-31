# FORK.md

- **上游倉庫**：[`Hao0321/claude-skill-code-cleanup`](https://github.com/Hao0321/claude-skill-code-cleanup)（MIT）
- **起點 Commit**：`3e0494689f94bea0e6b84eb39ec560405902cd1b`（`v0.25.0`，PR `4`，Issue `4`）
- **Fork 原因**：保留 Windows 原生驗證、靜態安全掃描紀錄與獨立上游追蹤，作為 `cleanup_scan.py`、`mutation_check.py`、`skill_mirror.py` 與 `context_intake.py` 設計參考。
- **安裝狀態**：尚未安裝至任何全域 Agent 目錄。

## 與上游差異摘要

詳見 [`docs/DIVERGENCE.md`](docs/DIVERGENCE.md)。主要為 README 頂部 fork 聲明、`.gitignore` 維護忽略區塊、以及將上游多 OS workflow 改為僅手動觸發（本 fork 由 `ci.yml` 執行 Windows 驗證）。

## Remote 設定

```text
origin   -> https://github.com/SanHsien/claude-skill-code-cleanup.git
upstream -> https://github.com/Hao0321/claude-skill-code-cleanup.git (push: no_push)
```
