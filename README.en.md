# claude-skill-code-cleanup (Windows Maintenance Fork)

[繁體中文](README.md) · English

Maintenance fork of [`Hao0321/claude-skill-code-cleanup`](https://github.com/Hao0321/claude-skill-code-cleanup) (MIT, baseline `v0.25.0` / `3e0494689f94`), providing two engineering skills (`code-cleanup-helper` and `run-benchmark-driven-rd`).

## Fork Scope

- Windows-only verification gate in `.github/workflows/ci.yml` and `tools/dev_check.ps1` (upstream multi-OS `provider-portability.yml` narrowed to `workflow_dispatch`).
- Weekly upstream tracking (`tools/check_upstream_updates.py` canonical), monthly dependency freshness check (`requirements.txt`: `tiktoken==0.11.0`), CodeQL, and Dependabot.
- Upstream `CHANGELOG.md` is kept untouched; fork decisions are tracked in [`docs/DECISIONS.md`](docs/DECISIONS.md).
- See [`FORK.md`](FORK.md), [`docs/DIVERGENCE.md`](docs/DIVERGENCE.md), and [`REVIEW.md`](REVIEW.md).

## Verification

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
```
