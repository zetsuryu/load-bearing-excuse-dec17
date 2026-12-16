"""Write the one-line load-bearing excuse entry."""

import os

ENTRY = (
    "Sorry, I pointed temp.acme.co at production for one weekend campaign; "
    "48,000 QR stickers in three warehouses now depend on it, "
    "and cardboard doesn't do redirects."
)


def main() -> None:
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()
