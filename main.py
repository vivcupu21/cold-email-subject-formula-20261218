"""Write the cold-email subject-line formula entry to the output folder.

The stored text pairs one reusable fill-in formula (name, trigger, peer
proof with a before/after metric, one small asset) with one filled
example, and this program checks the competition caps before writing.
"""

import os

MAX_CHARS = 280
MAX_WORDS = 40


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    with open(source, encoding="utf-8") as handle:
        text = handle.read().strip() + "\n"
    if not 1 <= len(text.strip()) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 280 characters")
    if len(text.split()) >= MAX_WORDS:
        raise ValueError("entry must stay under 40 words")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(text)


if __name__ == "__main__":
    main()
