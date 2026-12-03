"""Write the final boss name entry."""

import os

# Three words, spoken weight, no familiar fantasy name parts:
# a maternal figure whose domain is every ending there is.
NAME = "Mother of Endings"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NAME)


if __name__ == "__main__":
    main()
