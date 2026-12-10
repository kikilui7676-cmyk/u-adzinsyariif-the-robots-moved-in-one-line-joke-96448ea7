"""Write the one-line joke entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "My fridge hid my bacon behind the kale, ordered oat milk, "
    "and left a note: \"We're doing this for us.\""
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
