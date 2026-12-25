"""Runs after every edit. A broken file goes straight back to Claude, so it fixes it before you see it."""
import json, os, subprocess, sys
path = (json.load(sys.stdin).get("tool_input") or {}).get("file_path", "")
CHECK = {".py": [sys.executable, "-m", "py_compile", path], ".js": ["node", "--check", path], ".mjs": ["node", "--check", path]}
cmd = CHECK.get(os.path.splitext(path)[1])
if path.endswith(".json"):
    try: json.load(open(path, encoding="utf-8"))
    except ValueError as e: print(f"{path} is not valid JSON: {e}", file=sys.stderr); sys.exit(2)
elif cmd and os.path.exists(path):
    try: r = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    except FileNotFoundError: sys.exit(0)
    if r.returncode: print(f"{path} is broken:\n{r.stderr[-800:]}", file=sys.stderr); sys.exit(2)   # 2 = tell Claude
