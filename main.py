"""Last Light Inn - a one-line game pitch for the make.fun Shino bounty.

Writes exactly one pitch line (<=140 characters) to /output/entry.txt.
"""

import os

PITCH = (
    "LAST LIGHT INN: You run the only inn at the end of the world; "
    "each guest arrives dead, and breakfast decides who gets to live again."
)


def main() -> None:
    # Revision: validate length, single-line shape, and non-blank content
    # before writing anything, so an invalid pitch can never be emitted.
    assert 1 <= len(PITCH) <= 140, f"pitch must be 1-140 chars, got {len(PITCH)}"
    assert PITCH.strip(), "pitch must not be blank"
    assert PITCH.strip() == PITCH and "\n" not in PITCH
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(PITCH)
    except OSError:
        # Fallback for local runs where /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(PITCH)


if __name__ == "__main__":
    main()
