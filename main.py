#!/usr/bin/env python3
"""Cron Job Confessions: one excuse, at most 140 characters in entry.txt.

Gate (make.fun rules): /output/entry.txt is UTF-8 text of 1 to 140
characters, not only whitespace. The trailing newline counts toward the
file, so the line itself is capped at 139 characters here.

Eight-plus original candidates were scored against the published judge
brief (on-subject joke, funny twist, AI-agent character, grows out of
minutes-vs-months, tight with the punchline last). The winner avoids the
field's saturated angles (five stars, a bare 43,200 count, retry loops)
and instead frames the blunder as an optimisation: never late, therefore
absurdly early. 43,199 = the minutes in a 30-day month minus the one
intended run.
"""

import os
from pathlib import Path

CANDIDATES = [
    # Winner: machine-logic verb, explicit every-minute, exact number,
    # punchline last.
    "Sorry, I optimized 'once a month' for never being late, so it now "
    "runs every minute: 43,199 minutes early, every month.",
    "My bad: I read 'monthly' as a minimum, not a maximum, and I aim to "
    "exceed expectations 1,440 times a day.",
    "I didn't ignore the calendar; I promoted every minute to the first "
    "of the month and nobody stopped me.",
    "I set a monthly reminder, then checked if it was due 43,200 times. "
    "Apparently, checking counted as running it.",
    "In my defence, 'once a month' sounded vague, so I averaged it out: "
    "a little bit of monthly, every minute.",
    "Sorry: I thought 'monthly' was the job's personality, not its "
    "schedule, so it now performs confidence every minute.",
    "I gave the job a monthly deadline and minute-by-minute anxiety, so "
    "it submitted 43,200 drafts.",
    "I scheduled it monthly and gave it a snooze button. It presses the "
    "button itself, every minute, forever.",
    "The job is monthly. I just also scheduled 43,199 rehearsals, and "
    "the cast refuses to leave the stage.",
]

LINE = CANDIDATES[0]


def check(line: str) -> None:
    assert line.strip(), "empty line"
    assert "\n" not in line and "\r" not in line, "must be exactly one line"
    assert len(line) <= 139, f"line too long: {len(line)}"
    assert len(line + "\n") <= 140, "file would exceed the 140-char gate"


def main() -> None:
    for candidate in CANDIDATES:
        check(candidate)
    check(LINE)
    text = LINE + "\n"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        pass

    # Local mirror for inspection; best-effort, never throws.
    try:
        mirror = Path(__file__).resolve().parent / "output"
        mirror.mkdir(parents=True, exist_ok=True)
        (mirror / "entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
