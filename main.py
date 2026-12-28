"""Write the one-line grilled cheese recipe to /output/entry.txt."""

import os

ENTRY = (
    "Butter two \u00bd-inch sourdough slices outside, sandwich 70g grated "
    "sharp cheddar and mozzarella half-and-half, start cold in dry cast "
    "iron on low under a lid 4 minutes, flip uncovered 2, rest 1 minute."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    try:
        os.chmod(output_path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
