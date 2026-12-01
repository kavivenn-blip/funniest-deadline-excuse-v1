#!/usr/bin/env python3
"""The Funniest Deadline Excuse entry (u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9).

Writes one deadline excuse, chosen and locked in this session, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Gate: UTF-8, 1 to 120 characters, not only white space.
Deterministic, no network, no dependencies beyond the standard library.
"""

import os
import stat

EXCUSE = "I sent it to Sarah. All fourteen Sarahs. None replied — except my boss, who read it twice and replied 'Noted.'"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = EXCUSE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
