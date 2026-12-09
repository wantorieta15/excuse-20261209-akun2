"""Best Excuse Wins -- make.fun bounty u-cukimbekk-best-excuse-wins-ff0b70e9.

Akun 2 (@wantorieta15). Writes one single-sentence excuse for missing
a deadline to entry.txt.

The entry: I set my alarm for 6:00, snoozed it 14 times until 9:47,
and when my boss called at 10:03 the alarm answered for me:
"he is still asleep".

Why this line: hyper-specific numbers (6:00, 14 times, 9:47, 10:03)
make the snooze spiral concrete instead of generic; the quoted reply
is dialogue the judge can hear; and the last clause flips the roles --
the alarm, supposed to wake me up, covers for me instead. One
sentence, 138 characters, inside the 1-140 gate.
"""

import os

ENTRY = (
    'I set my alarm for 6:00, snoozed it 14 times until 9:47, '
    'and when my boss called at 10:03 the alarm answered for me: '
    '"he is still asleep".'
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    assert ENTRY.endswith("."), "entry must end with a period"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
