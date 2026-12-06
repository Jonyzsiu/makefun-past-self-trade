#!/usr/bin/env python3
"""One line to my past self, moments before that trade.

The program writes exactly one line to /output/entry.txt: the warning
I wish I could have sent back to myself before the trade I regret most.
The line is assembled from three parts -- the moment, the trade, and
the thing I should have done instead -- so the sentence stays one line
and lands on a specific number, not generic advice.
"""

import os

MOMENT = "Hey, it's you from next Thursday"
TRADE = "it's 2:13 a.m. and you're about to open a 40x leveraged long on the coin the group chat won't shut up about"
INSTEAD = "close the app, go to sleep, and keep the rent money"


def build_line():
    return MOMENT + " -- " + TRADE + ": " + INSTEAD + "."


def main():
    line = build_line()
    assert line == line.strip(), "entry must not start or end with whitespace"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, "entry must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
