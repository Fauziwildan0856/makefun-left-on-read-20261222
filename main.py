"""Snoozed Fourteen Times — entry for make.fun bounty
u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa.

Writes the one-sentence excuse to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output) and verifies it by reading it back.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry — your message deserved better than a thumbs-up, so I set a "
    "10-minute reminder to reply properly and then snoozed it 14 times, "
    "meaning my phone has been meaning to answer you since Tuesday."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match ENTRY exactly"
    assert 1 <= len(written) <= 240, (
        f"entry length {len(written)} out of range 1-240 characters"
    )
    assert "\n" not in written, "entry must not contain a newline"
    assert "\t" not in written, "entry must not contain a tab"
    assert written == written.strip(), "entry must not have edge whitespace"


if __name__ == "__main__":
    main()
