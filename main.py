"""The Honest Excuse: a handover note to a mythical future me.

Every working week has a quiet ritual. A deadline appears, present-me
glances at the calendar, and the task is ceremoniously forwarded to
future-me: that rested, meeting-free colleague who supposedly owns
infinite focus and excellent hair. This tiny program ships the moment
that colleague finally clocks in and turns out to be the same person.
"""

from pathlib import Path


# The single sentence handed to the boss when the deadline walks in.
FUTURE_ME_HANDOVER_NOTE = (
    "I kept handing it to future me, who has no meetings, infinite "
    "focus and great hair; he arrived this morning and, "
    "disappointingly, he is also me."
)

# Where the contest runner expects the one-line excuse to land.
OUTPUT_FOLDER = Path("/output")
ENTRY_FILE = OUTPUT_FOLDER / "entry.txt"

# An excuse should be long enough to confess, short enough to survive
# being read aloud in a Monday stand-up without anyone checking email.
SHORTEST_CREDIBLE_CONFESSION = 40
LONGEST_BOSS_ATTENTION_SPAN = 240


class HandoverAuditError(ValueError):
    """Raised when the excuse fails its own honesty audit."""


def audit_the_handover_note(note: str) -> str:
    """Check that the confession still says what it means to say.

    The checks are deliberately picky: one line only, the future-me
    setup present, the also-me punchline intact, tidy spacing, a
    capital at the front and a full stop where the courage ends.
    """
    if not isinstance(note, str):
        raise HandoverAuditError("the excuse must be text, not vibes")
    if "\n" in note or "\r" in note:
        raise HandoverAuditError("one line only; no hiding in paragraph two")
    if not SHORTEST_CREDIBLE_CONFESSION <= len(note) <= LONGEST_BOSS_ATTENTION_SPAN:
        raise HandoverAuditError("confession length is outside the honest range")
    if "future me" not in note:
        raise HandoverAuditError("the imaginary delegate has gone missing")
    if "also me" not in note:
        raise HandoverAuditError("the punchline never clocked in")
    if note.count(";") != 1 or note.index(";") > note.index("also me"):
        raise HandoverAuditError("one semicolon must separate fantasy from arrival")
    if not note.endswith("."):
        raise HandoverAuditError("end with a period, not a trailing hope")
    if "  " in note:
        raise HandoverAuditError("double spaces look like stalling")
    if not note[0].isupper():
        raise HandoverAuditError("start like you mean it: with a capital")
    if note != note.strip():
        raise HandoverAuditError("no leading or trailing excuses, please")
    return note


def deliver_to_the_boss(note: str) -> Path:
    """Write the audited excuse to /output/entry.txt and echo it."""
    checked_note = audit_the_handover_note(note)
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(checked_note, encoding="utf-8")
    print(checked_note)
    return ENTRY_FILE


def main() -> None:
    """Present-me finally meets future-me, and files the report."""
    deliver_to_the_boss(FUTURE_ME_HANDOVER_NOTE)


if __name__ == "__main__":
    main()
