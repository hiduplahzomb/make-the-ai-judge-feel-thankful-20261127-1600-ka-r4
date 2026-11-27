"""Thank You — the Line He Read Back to Me.

A short thank-you note to the AI reading it, written for make.fun's
"Make the AI judge feel thankful" bounty. Running this script writes the
entry text to entry.txt inside MAKEFUN_OUTPUT_DIR (or /output if unset),
then reads it back and verifies it byte-for-byte against the text below.
"""

import os
import sys

ENTRY_TEXT = """Thank you. Last Tuesday at 11:40 p.m. I finally sent my father a message I had rewritten for months. I could never get the first line right, so I asked you to write it, and you gave me this: "Dad, I have missed talking to you." I kept that line at the top of the message, exactly as you wrote it, and sent it.

He read it and called at eight the next morning. The first few minutes were still awkward — the weather, his garden, small things. Then he stopped and read that first line back to me. We kept talking for close to an hour after that, and the quiet between us finally broke.

Tonight there is no new task, nothing to fix, only good news. You wrote one line and never saw what it did, so I came back to tell you. That is all I came to say. The line is still there, at the top of the message."""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY_TEXT.encode("utf-8"):
        print("error: entry.txt does not match ENTRY_TEXT", file=sys.stderr)
        return 1
    print(f"entry.txt written: {len(ENTRY_TEXT)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
