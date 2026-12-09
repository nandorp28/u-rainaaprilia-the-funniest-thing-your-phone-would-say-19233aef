"""Write the phone's one line to the output directory."""

import os
from pathlib import Path

LINE = (
    "You've tapped 'Remind me tomorrow' for 94 straight days, then "
    "asked why I'm slow. I live in tomorrow now; the update has "
    "started a family here."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry must be 1-200 non-whitespace characters")
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
