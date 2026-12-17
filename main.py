#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument.

Writes a single deadpan house rule to /output/entry.txt. The trick is
mechanical, not rhetorical: the next person to type inherits two punishments
nobody wants -- hosting the holidays and reading the whole fight aloud to
Grandma -- so the thread stops itself. 19 words, well under the gate's
280-character cap.
"""

import os
import sys

LINE = (
    "House rule: next person to type hosts the holidays AND reads "
    "this entire thread aloud to Grandma. Your move."
)


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
