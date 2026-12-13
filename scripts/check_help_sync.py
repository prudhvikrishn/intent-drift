#!/usr/bin/env python3
"""Check that every command in the main skill appears in the help skill."""
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
main = (root / "skills/intent-drift/SKILL.md").read_text(encoding="utf-8")
help_text = (root / "skills/intent-drift-help/SKILL.md").read_text(encoding="utf-8")

section = re.search(r"^## Commands\n(.*?)(?=^## )", main, re.S | re.M)
if not section:
    sys.exit("No '## Commands' section found in the main skill.")

missing = []
count = 0
for line in section.group(1).splitlines():
    if not line.startswith("- `"):
        continue
    head = line.split(" — ")[0]
    for cmd in re.findall(r"`([^`]+)`", head):
        base = re.sub(r"\s*\[[^\]]*\]", "", cmd).strip()
        count += 1
        if not re.search(r"`" + re.escape(base) + r"[\s`\]]", help_text):
            missing.append(base)

if missing:
    sys.exit("Commands missing from the help skill: " + ", ".join(missing))
print(f"OK: all {count} commands in the main skill appear in the help skill.")
