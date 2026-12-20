#!/usr/bin/env python3
"""Write the one-line out-of-office auto-reply entry to MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

ENTRY = (
    "I am out until Monday. My auto-reply has already approved Marcus's "
    "$4,800 standing-desk request, and Finance is now asking why my "
    "signature says 'Interim CFO.'"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "entry.txt read-back mismatch"
    assert 1 <= len(ENTRY) <= 200, "entry outside 1-200 character cap"


if __name__ == "__main__":
    main()
