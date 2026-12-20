"""One Packet, One Genius Upgrade: write the entry sentence to /output/entry.txt."""

import os

ENTRY = (
    "Spoon chili crisp over the steaming bowl and swirl it through the broth, "
    "so every springy strand glistens with fragrant garlic, toasted crunch, "
    "and a tingling, savory burn."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
