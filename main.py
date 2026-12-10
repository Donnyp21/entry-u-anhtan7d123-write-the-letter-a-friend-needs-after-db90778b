import os
from pathlib import Path

LETTER = """Hey, I saw the chart. I know that hot-faced shame: the group chat was screaming, everyone seemed rich already, so you bought at the top — then watched it fall in silence, too embarrassed to type.

I bought mine at midnight off a stranger's green screenshot. My mistake wasn't picking wrong; it was borrowing other people's urgency. The lesson I kept: if I can't explain in one calm sentence why I'm buying, I'm not buying — I'm just afraid of being left out. Fear always wants me to hurry.

You are not behind, and this trade is not your story. Close the app tonight; eat, sleep. Tomorrow, before you touch anything, write that sentence down. If it won't come calmly, wait. Start there, with me."""


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT")
        or "/output"
    )
    path = Path(out_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
