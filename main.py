"""Living in the Recursion Stack

Entry for the make.fun micro
u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.

Writes the one-line entry text to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR (falling back to /output).
The text is 202 characters, inside the 1-280 character gate,
and is written as UTF-8 with no trailing newline so the file
content is exactly the entry line.
"""

import os

ENTRY = (
    'Just a quick cache tweak," I promised. Three days later I’m living '
    "in the recursion stack, eating error logs for breakfast, and the "
    "stack trace looks suspiciously like a family tree I didn’t know "
    "I had."
)


def output_dir() -> str:
    """MAKEFUN_OUTPUT_DIR if set and non-blank, else /output.

    An empty or whitespace-only variable must not silently turn
    into a relative path, so it falls back exactly like an unset
    one.
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    return raw.strip() or "/output"


def main() -> None:
    # Gate self-check: the sealed scorer accepts 1-280 characters
    # of UTF-8 that is not only whitespace. Fail loudly here rather
    # than writing an entry the gate would refuse.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert len(ENTRY) == 202, len(ENTRY)

    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Binary write of the encoded text: no newline translation and
    # no trailing newline, so the file is byte-for-byte the entry.
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
