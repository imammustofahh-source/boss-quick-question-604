"""One Line to Your Boss You'd Never Send.

One exact moment, not a generic work joke: the 6:04 p.m. Friday
'quick question' that became 14 slides presented Monday under the
boss's name, with the turn last — steal my typo too.

Revision: asserts now pin the 6:04 p.m. timestamp, the 14-slide count
and the closing typo turn separately.
"""
import os
from pathlib import Path

ENTRY = (
    "Your 6:04 p.m. Friday 'quick question' became 14 slides you "
    "presented Monday under your name — next time steal my typo "
    "too, so I know you read it."
)

assert 1 <= len(ENTRY) <= 200, len(ENTRY)
assert "\n" not in ENTRY  # one line only
assert "6:04 p.m. Friday" in ENTRY
assert "14 slides" in ENTRY
assert ENTRY.endswith("so I know you read it.")


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
