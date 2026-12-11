"""Write the restart popup entry as one UTF-8 line."""

import os
from pathlib import Path

ENTRY = "Restart required: 40 unsaved tabs, client demo in 30 seconds. We fixed a typo in 'productivity.' [Lose work now] [Lose it live for the client]"


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
