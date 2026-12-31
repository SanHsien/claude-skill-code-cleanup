# AGENTS.md

本倉庫是 `SanHsien/claude-skill-code-cleanup`（fork 自 `Hao0321/claude-skill-code-cleanup`，MIT），收錄 `code-cleanup-helper` 與 `run-benchmark-driven-rd` 兩個工程 Skills。

## 硬性邊界

- 僅對 `SanHsien/claude-skill-code-cleanup` 推送或開 PR，禁止對上游開 PR。
- 不改寫上游 `CHANGELOG.md`；任何上游持有檔案的修改均須登記於 [`docs/DIVERGENCE.md`](docs/DIVERGENCE.md)。
- 後續工作集中記於 [`ROADMAP.md`](ROADMAP.md)；`tools/check_upstream_updates.py` 與 `tools/check_dependency_freshness.py` 為艦隊正本，勿就地改寫。

## 驗證指令

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
```
