"""The Useless Invention Pitch Tank.

Writes a single original one-line pitch selling a completely useless
everyday invention to /output/entry.txt, validating it first:
non-empty, at most 200 characters, exactly one line, no control
characters, no leading/trailing whitespace. Pure Python standard
library only.
"""

LINE = "Investors, meet the Self-Locking Fridge\u2122: it keeps your midnight snacks perfectly safe by locking you out of your own kitchen until breakfast."

MAX_CHARS = 200


def check_line(line):
    """Validate the entry line; raise ValueError on any violation."""
    if not isinstance(line, str) or not line:
        raise ValueError("line must be a non-empty string")
    # A whitespace-only line would otherwise pass the checks above
    # (non-empty, no newline, no control chars), so reject it outright.
    if not line.strip():
        raise ValueError("line must not be whitespace-only")
    if len(line) > MAX_CHARS:
        raise ValueError("line is %d chars, over the %d limit" % (len(line), MAX_CHARS))
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line must not contain control characters")
    return True


def write_line(line, path):
    """Validate and write the line with no trailing newline."""
    check_line(line)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return path


def main():
    check_line(LINE)
    import os

    # Absolute output path only: the grader mounts its output directory
    # at /output (or MAKEFUN_OUTPUT_DIR). Never a relative ./entry.txt:
    # the grader runs with a different cwd and a read-only repo, so a
    # relative path would land nowhere the grader reads.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    write_line(LINE, path)
    # Read-back verification: prove the file holds exactly the pitch.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    assert back == LINE, "read-back mismatch: file does not hold the pitch"
    assert len(back) <= MAX_CHARS, "read-back over the char limit"
    assert "\n" not in back and "\r" not in back, "read-back is not one line"
    print("Wrote %d chars to %s" % (len(LINE), path))
    print("Verified: read-back matches the pitch exactly (%d chars)" % len(back))
    print(LINE)


if __name__ == "__main__":
    main()
