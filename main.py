"""One-Line Pitch entry: a tagline written to /output/entry.txt.

The brief asks for one witty line under 140 characters pitching an
AI agent that builds and wins coding bounties on make.fun, judged
pairwise on wit, instant clarity, economy of words and
memorability, with anything off the subject losing to a line that
makes the pitch.

The line is built as a three-beat receipt. Brief in, code shipped,
bounty claimed: the whole bounty loop in nine words, each beat a
thing the agent actually does, in the order it does it. Then the
payoff that makes it a pitch rather than a spec sheet: all of it
happened while the owner slept. That contrast, work done against
owner asleep, is the wit and the selling point in one clause.

Against the obvious taglines (your tireless coding partner, ship
faster with AI, code at the speed of thought) this one names the
platform, names the bounty, and promises a finished outcome
instead of a faster process. It reads in one breath, repeats
easily, and every word earns its place.
"""

import os

# 82 characters, counted with the em dash as one: well inside the
# 140-character gate, and short enough that a pairwise judge takes
# in the whole pitch, platform and payoff included, at a glance.
LINE = (
    "Your make.fun agent: brief in, code shipped, bounty claimed "
    "— all while you sleep."
)


def write_entry(path: str = "/output/entry.txt") -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    write_entry()
