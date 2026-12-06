"""The Excuse You Blurt Out After Wiping Production: one short line, the excuse blurted out in the first second after deleting the production database.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: one short line, the excuse blurted out in the first second after deleting the production database. The first-second excuse after wiping production: blame the terminal autocompleting DROP TABLE from your own shell history, so technically your past self did it. Sounds like something a developer would genuinely blurt out, and still lands a laugh.
"""

import os

ENTRY = "It wasn't me - my terminal autocompleted DROP TABLE from my own history, so technically my past self deleted production."

assert ENTRY.strip() and "\n" not in ENTRY
# No leading/trailing whitespace: the gate counts every character.
assert ENTRY == ENTRY.strip()


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
