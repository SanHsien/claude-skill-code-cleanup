# 路線圖

> 本 repo 後續工作的單一真相源。做完一項，就在同一個 commit 刪掉那一列；新工作只加在這裡。

## 現況

`2026-12-31` fork 自 `Hao0321/claude-skill-code-cleanup`（`3e04946`，`v0.25.0`，PR `4`，Issue `4`），完成採納前安全掃描、Windows CI、CodeQL、Dependabot、每月依賴新鮮度與三水位上游追蹤；尚未安裝至全域 Agent 目錄。

## 近期：可以直接動手

| 項目 | 為什麼 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |

## 中期：等條件成立再做

| 項目 | 觸發條件 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 審查上游新增 commit／PR／Issue | `Upstream check` 轉紅 | 更新 `docs/DECISIONS.md`、`docs/UPSTREAM.md` 與 `tools/upstream_baseline.json`；重跑安全掃描 | 維護者 | `.github/workflows/upstream-check.yml` |
| 評估 `tiktoken` 升版或 Python 3.14 相容 | 上游更新 `requirements.txt` 或需支援 Python 3.14 | 在乾淨 venv 驗證完整回歸與預算檢查 | 維護者 | `requirements.txt` |

## 刻意不做

| 不做什麼 | 理由 | 什麼情況下重新考慮 |
| --- | --- | --- |
| 改寫上游 `CHANGELOG.md` | 保留上游產品歷史以降低同步衝突 | 上游變更檔案配置 |
| 預設安裝進全部 Agent 全域目錄 | 需先避免與既有治理規則衝突 | 維護者明確指定單一 Agent 試用 |

## 維護方式

自有 fork，直推 `main`（不對上游開 PR）。改動後跑 `pwsh -NoProfile -File tools/dev_check.ps1`。
