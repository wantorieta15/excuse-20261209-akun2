"""One-line deadline excuse for the make.fun Best Excuse Wins bounty.

Account 2, handle wantorieta15. The program builds a single funny
sentence about missing a deadline and saves it as entry.txt so the
grader can read it back.

The joke works because every number is exact -- an alarm set for
6:00, snoozed fourteen times, a boss calling at 10:03 -- and because
the punchline lets the alarm itself do the talking, claiming its
owner is still asleep instead of waking him.
"""

from pathlib import Path
import os


def excuse():
    return "I set my alarm for 6:00, snoozed it 14 times until 9:47, and when my boss called at 10:03 the alarm answered for me: \"he is still asleep\"."


def write_entry(text):
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    line = excuse()
    if not 1 <= len(line) <= 140:
        raise SystemExit("excuse must be 1-140 characters long")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("excuse must be exactly one sentence")
    write_entry(line)


if __name__ == "__main__":
    main()
