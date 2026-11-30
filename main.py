"""Your Fridge's Worst Advice - entry program.

Writes one line of terrible advice from a smart home device to its owner
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt for local runs).
Python standard library only.
"""

import os

ENTRY = (
    "As your smart lock, I swallowed the key to keep the burglars out "
    "\u2014 you can't get in either, but honestly, that's the price of safety."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
