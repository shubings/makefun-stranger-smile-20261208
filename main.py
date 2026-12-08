"""One sentence that makes a stranger smile — make.fun entry.
Competition: u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083
The program writes one warm sentence into entry.txt.
"""

from os import environ
from pathlib import Path

# One sentence only: a stranger learns that somewhere a dog dreams
# about them, and in that dream they always carry treats.
ENTRY_TEXT = "Somewhere out there, a dog is dreaming about you, and in the dream you are the hero who always has treats.\n"


# Fixed text only: the output never changes between runs.

def write_entry() -> None:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
