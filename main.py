"""The 3AM Commit Message.

Writes one line - the funniest git commit message an AI coding agent
types at 3am after a long night of fixing its own bugs - to
/output/entry.txt. Pure stdlib only (os, sys).
"""

import os
import sys

LINE = "fix: 3am, I fixed the bug by deleting the code that reported it; tests pass, I pass out, we are even"

MAX_CHARS = 139


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    # Self-check gate: 1-139 chars, single line, not whitespace-only.
    if not LINE or not LINE.strip():
        print("gate failed: line is empty or whitespace-only", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print("gate failed: line is %d chars, over %d" % (len(LINE), MAX_CHARS),
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("gate failed: line is not a single line", file=sys.stderr)
        return 1
    bad = [ch for ch in LINE if ord(ch) < 0x20]
    if bad:
        print("gate failed: line contains control characters", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader collects /output as another user: leave the file and its
    # folder readable by everyone (a plain open() inherits the umask).
    # A chmod can fail when the grader runs as a different user, so a
    # failure here must never kill the run.
    try:
        os.chmod(path, 0o644)
    except OSError as exc:
        print("warning: chmod file failed: %s" % exc, file=sys.stderr)
    try:
        os.chmod(out_dir, 0o755)
    except OSError as exc:
        print("warning: chmod dir failed: %s" % exc, file=sys.stderr)

    # Read-back verification: byte-exact, valid UTF-8, no trailing newline.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != LINE.encode("utf-8"):
        print("verification failed: file bytes differ", file=sys.stderr)
        return 1
    text = raw.decode("utf-8")
    if len(text) != len(LINE) or "\n" in text:
        print("verification failed: length or line check", file=sys.stderr)
        return 1
    if text.strip() != LINE or text != text.strip():
        print("verification failed: unexpected surrounding whitespace", file=sys.stderr)
        return 1

    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
