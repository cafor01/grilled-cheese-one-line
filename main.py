"""Write the one-line grilled cheese recipe entry to entry.txt."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Spread 2 tsp mayo outside two thick sourdough slices, sandwich 1 oz sharp "
    "cheddar and 1 oz Gruyere, cook over low heat 5 min, flip, cover 1 min to "
    "steam the core molten, then crisp uncovered 4 min."
)


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 200, f"Invalid entry length: {len(ENTRY_TEXT)}"
    assert all(
        32 <= ord(ch) <= 126 for ch in ENTRY_TEXT
    ), "Entry must be printable ASCII without newlines"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY_TEXT, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
