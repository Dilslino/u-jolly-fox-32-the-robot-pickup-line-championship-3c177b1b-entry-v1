"""Robot pickup line entry: writes one single-line pickup line to /output/entry.txt.

Deterministic, no network, no environment input. The line is a fixed
string chosen for the judge's brief: a robot speaking, the joke growing
out of machine senses (scanning, spam filter), an unexpected turn at the
end, tight wording, charming rather than creepy.
"""

import os

MAX_CHARS = 200

LINE = "I scanned every face in this room in 0.3 seconds \u2014 yours was the only one my spam filter refused to delete."

# The entry is exactly this one line: no trailing newline, no extra text,
# so the gated file is byte-identical on every run.
assert "\n" not in LINE and "\r" not in LINE


def write_entry(text, out_dir):
    """Write the single line to entry.txt inside out_dir, no newline."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    return path


def main():
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit("pickup line must be 1-%d characters, got %d" % (MAX_CHARS, len(text)))
    try:
        path = write_entry(text, "/output")
    except OSError:
        path = write_entry(text, os.path.join(os.getcwd(), "output"))
    print("wrote %d chars to %s" % (len(text), path))


if __name__ == "__main__":
    main()
