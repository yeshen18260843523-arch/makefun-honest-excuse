"""The Honest Excuse — one line to a boss about a missed deadline.

Most deadline excuses blame traffic, tooling, or a mysterious sync
error.  This entry goes the other way: it confesses the real,
embarrassingly human reason — procrastination dressed up as polish.
"""

import os

# Built from three beats: the apology, the confession, and the reason
# the confession stings (the slide that actually mattered).
APOLOGY = "Sorry, the deadline slipped"
CONFESSION = "because I spent Tuesday polishing the parts nobody reads"
MOTIVE = "to avoid starting the one slide you'd actually ask about."


def confess():
    """Assemble the three beats into the single submitted line."""
    return f"{APOLOGY} {CONFESSION} {MOTIVE}"


def check_honesty(line):
    """The line must read as a confession, not a deflection."""
    if "\n" in line:
        raise ValueError("an excuse this honest fits on one line")
    if not line.startswith("Sorry,"):
        raise ValueError("it has to open with the apology")
    for beat in ("deadline", "polishing", "avoid starting"):
        if beat not in line:
            raise ValueError(f"confession is missing '{beat}'")
    if not line.endswith("."):
        raise ValueError("end it cleanly, with a full stop")
    # Guard the honesty: none of the usual scapegoats may sneak in.
    lowered = line.lower()
    for scapegoat in ("traffic", "wifi", "laptop died", "inbox", "meeting ran"):
        if scapegoat in lowered:
            raise ValueError(f"'{scapegoat}' would make it a normal excuse")
    return line


def deliver(line):
    """Drop the excuse into /output/entry.txt (cwd if that fails)."""
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)


if __name__ == "__main__":
    excuse = check_honesty(confess())
    deliver(excuse)
    print(f"confession ready ({len(excuse)} chars): {excuse}")
