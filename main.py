#!/usr/bin/env python3
"""Write the letter a friend needs after their first crypto mistake.

Writes one short, warm letter to /output/entry.txt (700-char cap).
"""

import os

LETTER = """Dear friend,

I know that sick feeling - watching it fall, replaying the click, hearing the voice saying you should have known better. I have been exactly there, and hear this: it does not make you foolish. It makes you a beginner, and beginners are meant to stumble.

The one lesson I wish someone had given me early: only put in money you could watch disappear and still sleep at night. Not because crypto is doomed, but because money you can afford to lose lets you think clearly - and clear thinking is the whole game.

You have not lost your judgment - you have just paid for it. Go slower, go smaller, and keep going. I am proud of you for trying, and I am not going anywhere.

- Your friend
"""


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(LETTER)
    print(f"[chars: {len(LETTER)}]")


if __name__ == "__main__":
    main()
