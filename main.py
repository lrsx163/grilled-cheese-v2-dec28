"""Write the one-line grilled cheese recipe to /output/entry.txt.

Technique notes behind the sentence: grated cheese melts faster and
more evenly than slices, so it can go fully molten on low heat before
the buttered sourdough scorches. Starting the sandwich in a cold, dry
cast-iron pan stretches that melting window further, and the lid traps
just enough steam to help the centre. The lid comes off for the flip so
the second crust crisps instead of steaming soft, and the one-minute
rest lets the cheese set from runny to a clean pull.
"""

import os

ENTRY = (
    "Butter two \u00bd-inch sourdough slices outside, sandwich 70g grated "
    "sharp cheddar and mozzarella half-and-half, start cold in dry cast "
    "iron on low under a lid 4 minutes, flip uncovered 2, rest 1 minute."
)


def main() -> None:
    # Competition gate: one sentence, 1-200 characters, single line.
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY:
        raise ValueError(f"entry breaks the gate: {len(ENTRY)} characters")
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
