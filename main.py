"""Write a fixed-text, deterministic letter capped at 700 characters."""

from pathlib import Path


LETTER = """Hey,

I know that 3 a.m. feeling: refreshing your phone, hoping the number will change so you won't have to tell anyone. I bought the top with rent money once. Then I lay beside my sleeping partner, too ashamed to put the phone down.

I called it tuition, but it only bought me something when I kept a rule: money I need this month stays out. Calling it a lesson didn't pay the rent.

You don't have to make it back tonight. You're not behind, and you're not stupid. Your account is smaller; you aren't. Come have coffee with me tomorrow. It's on me. No chart talk unless you ask.

— your friend"""

assert 1 <= len(LETTER) <= 700
assert LETTER.strip()


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
