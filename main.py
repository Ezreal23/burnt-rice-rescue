"""Save the Burnt Rice: write exactly three rescue steps to /output/entry.txt."""

import os

ENTRY = (
    "1. Off heat now, pot on damp towel; don't stir or scrape, "
    "lid ajar to vent burnt steam.\n"
    "2. Spoon only pale top rice into clean bowl, stopping above "
    "scorched layer; discard dark grains.\n"
    "3. Lay bread slice on top, cover 5 min to absorb smell; "
    "remove it, fluff gently, add no water.\n"
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
