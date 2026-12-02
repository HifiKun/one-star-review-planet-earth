#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry.

Writes one line, the funniest one-star review of Planet Earth, to
/output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).
"""

import os
from pathlib import Path

LINE = (
    # Three concrete planetary complaints in one breath: the climate
    # (heating broken), endless war (neighbours fighting since move-in),
    # and extinction (the refund desk went extinct) — review voice first.
    "One star. Beautiful from orbit, unliveable up close: "
    "heating broken, neighbours fighting since move-in, "
    "and the refund desk went extinct."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 159, f"entry is {len(text)} chars"
    assert "\n" not in text, "entry must be a single line"
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
