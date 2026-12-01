"""Publish the bundled one-line roast exactly as written.

The roast is stored in ``entry.txt`` beside this script. This program
moves those bytes, untouched, into the grader's output directory.
"""

import os
import sys


def _read_entry() -> bytes:
    folder = os.path.dirname(os.path.realpath(__file__))
    with open(os.path.join(folder, "entry.txt"), "rb") as handle:
        return handle.read()


def _write_output(data: bytes) -> None:
    folder = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


def main() -> int:
    data = _read_entry()
    if not data.strip():
        raise ValueError("entry.txt holds no text to deliver")
    if b"\x00" in data:
        raise ValueError("entry.txt must be plain text")
    _write_output(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
