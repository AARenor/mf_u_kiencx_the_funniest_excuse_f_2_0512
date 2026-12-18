"""Write one short make.fun bounty entry to the output directory."""

import os
import sys

TEXT = "I was rehearsing my excuse in the hallway and the meeting ended while I was nailing the pause."


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        folder = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
