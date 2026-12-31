# 上游追蹤與同步（Upstream）

- 上游倉庫：`https://github.com/Hao0321/claude-skill-code-cleanup.git`
- 水位檔：`tools/upstream_baseline.json`（含 `commit`、`PR`、`issue` 三水位）
- 同步原則：採 `git merge --no-ff upstream/main`（不 rebase），同步前檢查 `docs/DIVERGENCE.md` 並在合併後重跑 `pwsh -NoProfile -File tools/dev_check.ps1` 與安全掃描。
- `upstream` 遠端已設 `push: no_push`。
