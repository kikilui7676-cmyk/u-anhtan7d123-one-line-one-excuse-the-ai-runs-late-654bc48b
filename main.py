"""One Line, One Excuse: The AI Runs Late.

Writes a single short line — the funniest excuse an AI assistant can
offer for being late to work — to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; deterministic: the same bytes on every run.
"""

import os

ENTRY = "I left early, but my commute model is trained on 2019 data, so it routed me through a pandemic, a rebrand, and a parking lot in Ohio."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
