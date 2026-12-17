#!/usr/bin/env python3
"""One reply that ends any group-chat argument by raising the stakes."""

import os
from pathlib import Path

REPLY = (
    "New rule: whoever types next has to explain this whole thread "
    "to my mother, out loud, with voices. Choose wisely."
)


def destination() -> Path:
    chosen = os.environ.get("ENTRY_OUTPUT") or os.environ.get("OUTPUT_DIR")
    if chosen:
        candidate = Path(chosen)
        return candidate if candidate.suffix else candidate / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    assert len(REPLY) <= 280 and len(REPLY.split()) <= 25
    target.write_text(REPLY + "\n", encoding="utf-8")
    print(len(REPLY), "chars,", len(REPLY.split()), "words")


if __name__ == "__main__":
    main()
