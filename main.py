"""Write the entry for this make.fun bounty to /output/entry.txt."""

import os

ENTRY = "By 2030, my car will drive itself, my fridge will shop itself, and I'll still walk into a room and forget why."
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert ENTRY == ENTRY.strip(), "entry must not carry padding"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
