"""One Line to Your Boss You'd Never Send.

One concrete scene, specific numbers, turn in the last clause,
per the winner patterns in the make.fun playbook.
"""
import os
from pathlib import Path

ENTRY = "Your 6:04 p.m. Friday 'quick question' became 14 slides you presented Monday under your name — next time steal my typo too, so I know you read it."

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
