# Homework 2: Text Analysis and Speech Assistant

Reads a local article, calls Baidu AI natural language processing APIs, saves analysis results, and generates a speech output file.

## Files

| File | Purpose |
|---|---|
| `UseAIService.py` | Main entry point. |
| `AIService.py` | Baidu NLP and TTS service wrapper. |
| `config.py` | API keys and input/output paths. |
| `article.txt` | Input text. |
| `result.txt` | Saved analysis output. |
| `README_CN.md` | Existing Chinese assignment README. |

## Run

```powershell
python "UseAIService.py"
```

Update `config.py` with valid Baidu API credentials before running.
