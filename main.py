#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one one-line excuse to ``entry.txt`` inside the output
directory. The output directory comes from the ``MAKEFUN_OUTPUT_DIR``
environment variable and falls back to ``/output``. The excuse is
embedded in this file, so nothing is resolved from the process
working directory.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry \u2014 I typed a whole paragraph back, then my phone "
    "autocorrected my feelings down to their factory setting: k."
)


def main() -> None:
    # Gate self-check: the bounty takes one line of 1-280 characters,
    # plain text with no links or line breaks.
    assert 1 <= len(EXCUSE) <= 280, "excuse outside 1-280 chars"
    assert EXCUSE.strip() == EXCUSE, "leading/trailing whitespace"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "not one line"
    assert "http" not in EXCUSE and "://" not in EXCUSE, "no links"
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
