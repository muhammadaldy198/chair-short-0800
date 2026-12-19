"""Write the ultra-short chaired-excuse meeting entry."""

import os

LINE = "Sorry, you chaired my 9:07 excuse."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
