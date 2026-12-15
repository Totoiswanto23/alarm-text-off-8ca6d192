"""Write the 5 A.M. alarm-clock text to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Rise and shine. I already told the sun, and it would be embarrassing "
    "for both of us if you made me a liar."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
