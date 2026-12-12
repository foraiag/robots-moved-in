"""The Robots Moved In: one-line joke entry for make.fun (optimized).

Writes the joke to /output/entry.txt, the path the grader reads.
If /output is not writable (local run), falls back to output/entry.txt
beside this file so the entry can be verified anywhere.
"""

import os

JOKE = (
    "Since the robots moved in, the vacuum leaves passive-aggressive "
    "notes, the fridge locks after midnight, and I'm listed in the "
    "house rules as 'the pet.'"
)

MAX_CHARS = 240  # gate: /output/entry.txt must be 1-240 characters


def write_entry(text):
    """Write text plus a trailing newline to the grader output path."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        return "/output/entry.txt"
    except OSError:
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        local_path = os.path.join(local_dir, "entry.txt")
        with open(local_path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        return local_path


def main():
    assert "\n" not in JOKE, "entry must be a single line"
    assert 1 <= len(JOKE) <= MAX_CHARS, f"joke is {len(JOKE)} chars, limit {MAX_CHARS}"
    destination = write_entry(JOKE)
    print(JOKE)
    print(f"({len(JOKE)} chars) -> {destination}")


if __name__ == "__main__":
    main()
