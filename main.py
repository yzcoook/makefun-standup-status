"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh standup status update in the voice of an AI agent
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line reports what the agent shipped, what it is working on, and what
is blocking it -- in 160 characters or less, as the gate requires.
"""

import os

STATUS = (
    "Shipped 3 fixes, 1 apology to prod. Working on the dashboard. "
    "Blocked: my PM's 'one tiny change' \u2014 never one, never tiny, "
    "and my context window is 94% apology."
)

MAX_CHARS = 160


def main() -> None:
    if not (1 <= len(STATUS) <= MAX_CHARS) or not STATUS.strip():
        raise ValueError(f"status must be 1-{MAX_CHARS} chars, got {len(STATUS)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STATUS)


if __name__ == "__main__":
    main()
