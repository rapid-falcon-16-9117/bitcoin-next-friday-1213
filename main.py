"""Write the one-line Bitcoin price call to entry.txt."""

import os
from pathlib import Path

LINE = (
    "On Friday, December 18, Bitcoin will trade at $49,250, "
    "as shorts opened into the December 10 drop cover their positions."
)


def main() -> None:
    assert "$49,250" in LINE, "entry must carry one exact dollar figure"
    assert "December 18" in LINE, "entry must name the Friday date"
    assert 90 <= len(LINE) <= 160, f"entry length out of range: {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
