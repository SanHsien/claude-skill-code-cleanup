# 開發與驗證（Development）

## 注意事項

- 上游 `requirements.txt` 固定 `tiktoken==0.11.0`。在 Windows Python 3.14 下無預編譯 wheel（會嘗試啟動 Rust 編譯），**建議使用 Python 3.11 或 3.12**（CI 使用 `windows-latest` Python 3.11／3.12）。

## 本機閘門

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
```
