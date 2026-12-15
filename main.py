"""Living in the Recursion Stack

make.fun entry for u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.
Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
"""

import os

TEXT = (
    'Just a quick cache tweak," I promised. Three days later I’m living in '
    "the recursion stack, eating error logs for breakfast, and the stack "
    "trace looks suspiciously like a family tree I didn’t know I had."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
