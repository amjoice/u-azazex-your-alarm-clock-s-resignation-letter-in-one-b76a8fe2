#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes one line to /output/entry.txt: an alarm clock's resignation
letter to the owner who keeps hitting snooze.

Nine candidates were sparred against the judge brief (conviction,
comic timing, originality, economy). The phone-as-successor drafts
lost as recycled; the counted grievance survived. Final line: the
clock was hired to wake, not to be snoozed 3,412 times into
nine-minute negotiations, and its handover names the snooze button
-- the only colleague the owner listens to -- as the shift cover.
Deadpan HR formality, no bolted-on pun, 191 of 199 characters.
"""

import os

LINE = (
    "I resign effective tomorrow at 6:00: I was hired to wake you, "
    "not to be snoozed 3,412 times into nine-minute negotiations; "
    "the snooze button, the only colleague you listen to, takes my shift."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry length {len(LINE)} outside gate 1-199")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
