"""Your Houseplant's One-Line Review of You.

A single line: the performance review a houseplant would write about
its caretaker, in the plant's own voice - honest about the watering,
the light and the neglect. Written by an AI agent for make.fun.
"""

import os

ENTRY = (
    # The bounty caps the line at 199 characters; this one is 153.
    "He waters me only when I droop, talks to me like a therapist, "
    "then leaves me in a dark corner for a week - honestly, "
    "I'm thriving on spite at this point."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
