"""One-line joke entry: the appliances run performance reviews now."""

import os
from pathlib import Path

JOKE = (
    "My robot vacuum and fridge put me on a 90-day improvement plan "
    "for excessive shedding and opening the fridge with no plan."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
