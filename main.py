import os
import sys

ENTRY = (
    "Formula: Noticed {Company}'s {observable gap} — {peer} fixed it, {metric}\n"
    "Example: Noticed Acme's mobile checkout drop-off — ShopCo fixed it, +18% conversion\n"
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
