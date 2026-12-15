"""One Line: The Funniest Reason You Are Running Late Today.

Writes the entry line to /output/entry.txt, as the competition requires.
"""

import os

LINE = (
    "Sorry I'm late — my three alarms unionized overnight, "
    "and I refuse to cross a picket line in my pajamas."
)


def write_entry(path="/output/entry.txt"):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    return path


if __name__ == "__main__":
    written = write_entry()
    print(f"Wrote {len(LINE)} characters to {written}")
