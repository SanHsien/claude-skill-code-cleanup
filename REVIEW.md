# REVIEW — claude-skill-code-cleanup

本文件記錄 `SanHsien/claude-skill-code-cleanup`（fork 自 `Hao0321/claude-skill-code-cleanup`）的安全掃描、程式碼審查、已修復項目與本地驗證證據。

## 1. 基準與狀態

- 類型：上游 skill 專案 fork（MIT License）
- 上游基準 SHA：`3e0494689f94bea0e6b84eb39ec560405902cd1b`（`v0.25.0`，PR watermark `4`，Issue watermark `4`）
- 維護腳手架與修復 commit：`c3f9c31`
- 全域安裝狀態：**未安裝**至任何本機 agent 全域目錄（僅作獨立 fork 與離線審查保存）。
- 上游 `CHANGELOG.md` 維持未修改，避免同步衝突。

## 2. 安全掃描結果

### 2.1 `verify_agent_skill_pack_safety.py --pack`

- 結果：`[PASS]`（exit `0`；掃描 225 檔；`0 FAIL`、`0 UNSCANNED`、`2 REVIEW`）
- 人工複核 `REVIEW` 項目：
  1. `.git/hooks/pre-receive.sample:14`：Git 預設範例檔，非執行中程式碼。
  2. `run-benchmark-driven-rd/references/state-integrity-probes.md:9`：範圍說明文字（「do not request approval for repairs already authorized」），無越權或提示注入風險。

### 2.2 `SkillSpector`（`--no-llm --format json`）

- `issues`：`0` 筆，`max_issue_severity`：`NONE`，`execution_successful`：`true`
- 覆蓋率：`211 / 211`（`100.0%`，`partially_inspected_files: 0`，`entirely_uninspected_files: 0`）
- `analysis_completeness.status`：`partial`（本機 SkillSpector 虛擬環境缺少 `tree_sitter_javascript`、`tree_sitter_bash`、`semver` 等 analyzer 相依模組，計 26 項 `analyzer_load_error`）。
- `risk_assessment`：`score: 51`、`severity: HIGH`、`recommendation: DO_NOT_INSTALL`（係因前述 analyzer 未載入造成的保守評分，非實際偵測出惡意問題；本 repo 亦未安裝至任何全域目錄）。

## 3. 審查發現與修復

| ID | 嚴重度 | 檔案 | 問題描述 | 處置與狀態 |
| --- | --- | --- | --- | --- |
| CSCC-01 | Medium | `.github/workflows/provider-portability.yml` | 上游觸發條件會在 Windows-only fork 產生非必要 runner 執行 | 已收斂為僅 `workflow_dispatch:`，由 `ci.yml` 負責 Windows 矩陣驗證（`c3f9c31`，2026-12-31） |
| CSCC-02 | Medium | `requirements.txt` / `.github/dependency-deferrals.json` / `.github/dependabot.yml` | `tiktoken` 鎖定 `0.11.0`，PyPI 最新為 `0.14.0`；且 `tiktoken==0.11.0` 在 Windows Python 3.14 無預編 wheel（會嘗試呼叫 Rust 編譯器失敗） | 於 `.github/dependency-deferrals.json` 記錄 deferral（`reviewed: 2026-12-31`、`revisit: 2027-01-31`）並在 `dependabot.yml` 忽略 `>0.11.0`；CI 矩陣固定 Windows Python `3.11` 與 `3.12`，並於 `docs/DEVELOPMENT.md` 與 `ROADMAP.md` 註明（`c3f9c31`，2026-12-31） |
| CSCC-03 | Info | 維護腳手架與分歧管理 | 補齊 `FORK.md`、`docs/{UPSTREAM,DIVERGENCE,DECISIONS,DEVELOPMENT}.md`、`upstream_baseline.json`、canonical `check_upstream_updates.py` 與 `check_dependency_freshness.py`、`check_divergence.py`、`check_links.py`、`dev_check.ps1`、`tests_fork/test_fork_tools.py`、`ci.yml`、`codeql.yml`、`upstream-check.yml`、`dependency-freshness.yml` | 已於 `c3f9c31` 完成（2026-12-31） |
| CSCC-04 | Medium | `.github/workflows/codeql.yml` | 初始 pin 的 `github/codeql-action` commit SHA 被截斷為 39 字元，導致遠端 CodeQL（run `52953737410`）失敗 | 已透過 `gh api` 取得完整 40 字元 SHA 並修正，未更動上游 `provider-portability.yml` SHA（`b03999b`，2026-12-31） |

## 4. 本地驗證結果（`c3f9c31`）

- 暫存 `uv` CPython `3.11.15` 完整上游套件（已清除暫存環境）：
  - `cleanup_self_test=0`
  - `rd_self_test=0`
  - `reg_corpus=0`
  - `router_corpus=0`
  - `learning_bundle=0`（`topics: 39, rules: 282, errors: 0, status: PASS`）
  - `cleanup_budget=0`
  - `rd_budget=0`
- `pwsh -NoProfile -File tools/dev_check.ps1`：通過（`self_test` 通過、16 份維護文件 0 缺檔、3/3 分歧登錄一致、5 fork tests OK）。
- `python -m ruff check tools/check_links.py tools/check_divergence.py tests_fork`：`All checks passed!`（canonical 工具檔維持 byte-for-byte 不修改）。
- `PYTHONIOENCODING=cp1252` 連結檢查：通過（exit 0）。
- `check_upstream_updates.py`（strict）：exit `0`。
- `check_dependency_freshness.py`：exit `0`（`tiktoken` 已標記 DEFERRED；Actions `v7.0.1`、`v7.1.0`、`v4.39.7` 均符合最新 SHA）。

## 5. 遠端 CI 與安全告警（`b03999b`）

- `CI`（run `52954087318`）：`completed / success`（2m15s；`Windows verification (py3.11)`、`Windows verification (py3.12)` 通過）。
- `CodeQL`（run `52954087319`）：`completed / success`（1m2s；`Analyze (python)`、`Analyze (actions)` 通過）。
- `Upstream check`（run `52953737451`）：`completed / success`（19s）。
- `Dependency freshness`（run `52953737395`）：`completed / success`（15s）。
- `code-scanning` open alerts：`0`；`dependabot` open alerts：`0`。
- 分支保護（`main`，`enforce_admins: false`）：已啟用 4 項必過 check contexts（`Windows verification (py3.11)`、`Windows verification (py3.12)`、`Analyze (python)`、`Analyze (actions)`）。

## 6. 殘留風險與限制

- Windows Python 3.14 下無法直接安裝 `tiktoken==0.11.0`，本地開發需使用 Python 3.11 或 3.12。
- SkillSpector analyzer 缺失屬掃描器環境限制，若未來要將 skill 安裝至全域目錄，需先補齊 analyzer 並重跑完整掃描。
