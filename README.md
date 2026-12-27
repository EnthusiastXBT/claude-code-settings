# 12 Claude Code settings, ready to copy

![12 Claude Code settings](cover.png)

One file. Copy it once and Claude Code plans first, can't read your secrets and shows a fuel gauge.

## Install

1. You already have a `~/.claude/settings.json`? Make a copy of it first.
2. Copy `settings.json`, `statusline.py` and `after_edit.py` into the folder `~/.claude/`
3. Start Claude Code again. You need Python for the gauge and the auto check.

Or let Claude do it: *"Read this repo: github.com/EnthusiastXBT/claude-code-settings. Show me which lines are new for me. Add only the ones I say yes to."*

## What each line does

| # | Key | Set to | Why |
|---|---|---|---|
| 1 | `permissions.defaultMode` | `"plan"` | Claude reads and plans. It changes files only after your yes |
| 2 | `permissions.deny` | `Read(./.env)` | your keys stay closed |
| 3 | `permissions.allow` | `npm test`, `git diff` | no more questions about safe commands |
| 4 | `effortLevel` | `"high"` | thinks longer on hard jobs |
| 5 | `model` | `"opus"` | your model from the first second |
| 6 | `statusLine` | `statusline.py` | shows how full the chat is |
| 7 | `hooks` | `after_edit.py` | checks every edited file. Broken? Claude hears it first |
| 8 | `sandbox.enabled` | `true` | commands run in a closed box (Mac, Linux and WSL2) |
| 9 | `fallbackModel` | `["sonnet"]` | Opus is busy? The job goes on |
| 10 | `outputStyle` | `"Concise"` | short answers |
| 11 | `cleanupPeriodDays` | `90` | old chats stay for 90 days |
| 12 | `language` | `"english"` | write your own language here |

The gauge looks like this:

```
Opus 5.6  ██████░░░░ 62%  $0.42  my-bot
```

All keys: [official settings page](https://code.claude.com/docs/en/settings).

Made with Claude Code by [@EnthusiastXBT](https://x.com/EnthusiastXBT).
