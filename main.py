#!/usr/bin/env python3
"""Write the final boss name to the make.fun output file.

Entry for make.fun's "Name the Final Boss" bounty
(u-shino-name-the-final-boss-bba81f6d): a single original boss name,
one to three words and nothing else.
"""

import os

NAME = "The Last Silence"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 60 characters,
    # not only white space. Fail loudly if the name ever breaks that.
    if not (1 <= len(NAME) <= 60):
        raise SystemExit(
            f"entry must be 1-60 characters, got {len(NAME)}: {NAME!r}"
        )
    if not NAME.strip():
        raise SystemExit("entry must not be only white space")
    if len(NAME.split()) > 3:
        raise SystemExit(f"entry must be 1-3 words, got {NAME!r}")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()
