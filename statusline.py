"""The fuel gauge. Claude Code sends JSON, we print one line: model, how full the chat is, cost, folder."""
import json, os, sys
d = json.load(sys.stdin)
sys.stdout.reconfigure(encoding="utf-8")
used = (d.get("context_window") or {}).get("used_percentage") or 0
full = round(used / 10)
color = "\033[32m" if used < 50 else "\033[33m" if used < 75 else "\033[31m"
hint = "" if used < 75 else "  type /compact or /clear"
cost = (d.get("cost") or {}).get("total_cost_usd") or 0
folder = os.path.basename((d.get("workspace") or {}).get("current_dir") or "")
print(f"{(d.get('model') or {}).get('display_name', '?')}  {color}{'█' * full}{'░' * (10 - full)} {used:.0f}%\033[0m  ${cost:.2f}  {folder}{hint}")
