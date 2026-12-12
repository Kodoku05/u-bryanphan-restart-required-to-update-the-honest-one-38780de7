"""Write the restart popup entry as one UTF-8 line."""

import os
from pathlib import Path

ENTRY = "Restart required: 40 unsaved tabs, client demo in 30 seconds. We fixed a typo in 'productivity.' [Lose work now] [Lose it live for the client]"


POPUP_LIMIT = 160
BUTTON_COUNT = 2


def popup_is_well_formed(text):
    """Guard the judged popup against accidental truncation or drift."""
    if len(text) > POPUP_LIMIT:
        return False
    if text.count("[") != BUTTON_COUNT:
        return False
    if text.count("]") != BUTTON_COUNT:
        return False
    return text.startswith("Restart required:")


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    if not popup_is_well_formed(ENTRY):
        raise SystemExit("popup text failed its own sanity guard")
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
