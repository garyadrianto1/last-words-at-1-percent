#!/usr/bin/env python3
"""Entry for the make.fun bounty "Last Words at 1 Percent".

Writes one line of last words from a phone at 1% battery to
entry.txt inside $MAKEFUN_OUTPUT_DIR (or the current working
directory when that variable is unset or empty).
"""

import os
from pathlib import Path

LINE = "1%. Relax — my ghost still runs Find My. I know where you left me."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    target = Path(out_dir) / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").strip()
    assert 1 <= len(written) <= 200, "entry length outside the 1-200 character gate"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
