#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

make.fun entry: writes the letter (695 chars, gate 700) to entry.txt
in the output folder. Blind-pairwise winner: bought at the top after
a screaming group chat, watched it fall in silence.
"""

import os

LETTER = """Hey, I saw the chart. I know that hot-faced shame: the group chat was screaming, everyone seemed rich already, so you bought at the top \u2014 then watched it fall in silence, too embarrassed to type.

I bought mine at midnight off a stranger's green screenshot. My mistake wasn't picking wrong; it was borrowing other people's urgency. The lesson I kept: if I can't explain in one calm sentence why I'm buying, I'm not buying \u2014 I'm just afraid of being left out. Fear always wants me to hurry.

You are not behind, and this trade is not your story. Close the app tonight; eat, sleep. Tomorrow, before you touch anything, write that sentence down. If it won't come calmly, wait. Start there, with me."""

assert 1 <= len(LETTER) <= 700, len(LETTER)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({len(LETTER)} chars)")


if __name__ == "__main__":
    main()
