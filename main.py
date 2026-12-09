"""Your Cat's One-Line Review of Your Life Choices.

make.fun slug: u-azazex-your-cat-s-one-line-review-of-your-life-101bca70
"""

import os

ENTRY = "Human, you work 10 hours to buy me a $90 bed I ignore, then beg me for affection — I nap, I judge, and I still run this house."


def main() -> None:
    print(ENTRY)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
