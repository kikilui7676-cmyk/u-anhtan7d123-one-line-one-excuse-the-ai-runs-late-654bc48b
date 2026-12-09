"""Entry for One Line, One Excuse: The AI Runs Late.

Writes a single excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is stored as words and joined, so the file stays exact.
"""

import os


WORDS = [
    "I", "left", "early,", "but", "my", "commute", "model", "is",
    "trained", "on", "2019", "data,", "so", "it", "routed", "me",
    "through", "a", "pandemic,", "a", "rebrand,", "and", "a",
    "parking", "lot", "in", "Ohio.",
]


def compose_line(words):
    text = " ".join(words)
    if len(text) != 133:
        raise SystemExit("bad entry length: %d" % len(text))
    return text


def write_entry(text):
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    write_entry(compose_line(WORDS))
