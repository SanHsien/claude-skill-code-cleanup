# 設計決策（Decisions）

## 2026-12-31：建立 `SanHsien/claude-skill-code-cleanup` Windows 維護 fork

- **起點**：`Hao0321/claude-skill-code-cleanup@3e0494689f94bea0e6b84eb39ec560405902cd1b`（MIT、`v0.25.0`、PR `4`、Issue `4`）。
- **只維護 Windows**：上游 `.github/workflows/provider-portability.yml` 涵蓋 Linux/macOS/Windows 六格矩陣；依艦隊政策改為僅 `workflow_dispatch`（保留檔案降低同步衝突），改由 `.github/workflows/ci.yml` 在 `windows-latest`（Python 3.11／3.12）執行完整驗證。
- **不改寫上游 `CHANGELOG.md`**：維持上游產品歷史。
- **不預裝至全域 Agent 目錄**：先維持獨立維護與設計參考，避免與既有規則衝突。
