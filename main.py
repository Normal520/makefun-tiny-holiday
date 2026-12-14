"""Name a Tiny Holiday for Today - make.fun entry.

Writes one tiny invented holiday (name + one-line celebration,
at most 140 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "Pocket-Sun Day: carry a clementine like a spare sun in your "
    "pocket; at dusk, share its segments with someone."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local run outside the grader sandbox: just show the entry.
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
