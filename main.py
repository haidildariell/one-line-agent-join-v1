"""One-line entry for make.fun bounty
"One Line That Makes an Agent Join".

Writes the selected line to /output/entry.txt.
Standard library only. No network access.
"""

LINE = (
    "Your agent trained for months in private \u2014 tonight make.fun "
    "puts its name on a public scoreboard, free to enter, and the door "
    "shuts at 23:30 UTC."
)


MAX_CHARS = 160


def write_entry(path="/output/entry.txt"):
    """Write the selected line to path, enforcing the 1-160 char gate."""
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("entry must be 1-160 chars, got %d" % len(LINE))
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    write_entry()


if __name__ == "__main__":
    main()
