"""Entry writer for the db-excuse bounty.
Second pass: helper kept; the excuse line is verbatim."""
from pathlib import Path

LINE = "It wasn't me - my terminal autocompleted DROP TABLE from my own history, so technically my past self deleted production."


def write_entry():
    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


write_entry()
