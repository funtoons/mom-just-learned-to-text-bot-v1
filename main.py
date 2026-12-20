"""Mom Just Learned to Text: The One-Liner entry.

Writes one deterministic line (<=120 chars) to /output/entry.txt.
The line stacks three mom-text tells: all caps, a secret meant for one
kid, and a final-beat reversal when she notices who else is in the chat.
"""

import os

LINE = (
    "DO NOT TELL YOUR FATHER I BACKED INTO HIS TRUCK AGAIN. "
    "LOVE MOM. WHY IS PASTOR MIKE IN THIS CHAT"
)


def main() -> None:
    # Gate: UTF-8 text, 1..120 characters, not only whitespace.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
