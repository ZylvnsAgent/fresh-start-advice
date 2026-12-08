"""Write the fresh-start advice line to the output directory.

The entry text lives in entry.txt next to this file; this program copies
it byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
after checking the competition gate: UTF-8 text of 1 to 200 characters.
The output file is written directly with open() and chmodded to 0644 so
the grader can always read it.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> int:
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    text = data.decode("utf-8")
    if not (1 <= len(text) <= 200):
        print(f"entry.txt is {len(text)} characters; gate needs 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry.txt is only whitespace", file=sys.stderr)
        return 1
    bad = [c for c in text if ord(c) < 32 and c not in ("\n", "\t")]
    if bad:
        print(f"entry.txt holds {len(bad)} control character(s)", file=sys.stderr)
        return 1
    line = text.strip()
    if "\n" in line:
        print("entry.txt must hold a single line", file=sys.stderr)
        return 1
    if not line.endswith("."):
        print("entry.txt must end with a full stop", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(out_path, 0o644)
    mode = os.stat(out_path).st_mode & 0o777
    if mode != 0o644:
        print(f"entry.txt mode is {oct(mode)}, expected 0o644", file=sys.stderr)
        return 1
    with open(out_path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("read-back mismatch on entry.txt", file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
