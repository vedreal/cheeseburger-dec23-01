"""Write the one-line cheeseburger recipe to entry.txt in the output dir.

The line is a complete McDonald's-style cheeseburger recipe in 154 of
160 characters: soft plain bun, thin beef patty, American cheese,
pickles, diced onion, ketchup and mustard, in cooking order.
Candidate scoring against the judge brief is in NOTES.md.
"""

import os

LINE = (
    "Toast soft plain bun; sear thin 45g beef patty 40s/side, "
    "salt+pepper, melt American cheese atop; add 2 pickles, "
    "diced onion, ketchup, mustard; wrap 1 min."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    # The winning line is 154 characters, inside the cap, one line.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "entry must be exactly one line"
    # Judge criterion 2: every classic element must be named.
    for element in ("soft plain bun", "thin 45g beef patty",
                    "American cheese", "pickles", "diced onion",
                    "ketchup", "mustard"):
        assert element in LINE, f"missing classic element: {element}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
