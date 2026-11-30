#!/usr/bin/env python3
"""PreToolUse guard for Bash: Kie.ai credits may only be spent through
`tools/kie/kie.py generate ... --approved-credits N` (which the permission
rules also make the user approve every time). Blocks any other route to
Kie's task-creating endpoints."""
import json
import re
import sys

try:
    data = json.load(sys.stdin)
except ValueError:
    sys.exit(0)

cmd = (data.get("tool_input") or {}).get("command") or ""
spends = re.search(r"jobs/createTask|/api/v1/(veo|runway|gpt4o-image|flux|omni)/[a-z/-]*(generate|create|extend)", cmd, re.I)
via_cli = re.search(r"kie\.py\s+generate\b", cmd)

if via_cli and "--approved-credits" not in cmd:
    print("Blocked: Kie generation needs --approved-credits <N>, the total the user explicitly approved "
          "after seeing the cost quote.", file=sys.stderr)
    sys.exit(2)

if spends and not via_cli:
    print("Blocked: Kie.ai task creation spends credits. Use `python3 tools/kie/kie.py generate ... "
          "--approved-credits <N>`, and only after the user has approved the quoted cost.", file=sys.stderr)
    sys.exit(2)

sys.exit(0)
