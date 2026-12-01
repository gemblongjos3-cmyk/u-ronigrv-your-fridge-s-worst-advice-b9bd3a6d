"""Entry for make.fun's "Your Fridge's Worst Advice" bounty.

The program writes the worst advice the fridge would give to
/output/entry.txt.
"""

import os

ENTRY = "That salad has been here three days. Throw it out and eat the cake — I kept it cold for you, ungrateful."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning advice, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
