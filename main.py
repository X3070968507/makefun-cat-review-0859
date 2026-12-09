import os

# Fixed entry text, revised in the cat's own voice.

ENTRY = "Five stars for the warm lap, one star for the career that keeps leaving it; would nap on this human again."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
