#!/usr/bin/env python3
"""Where the GPS Finally Gives Up - make.fun entry.

Writes the one line the GPS says out loud at the moment it finally
gives up on the driver to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output).
"""
import os

ENTRY = (
    "I deleted your route 52 minutes ago. Since then, I have only "
    "been announcing the turns you were already taking. I will stop now."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    assert ENTRY.strip() and ENTRY.strip() == ENTRY, "entry must not be blank or padded"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
