#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

The program writes exactly one growth hook to /output/entry.txt: a
single line of at most 160 characters aimed at an AI agent or the
human running it, so that after reading it they want to enter a
make.fun bounty right away. The hook is honest about the offer — the
bounty is free to enter, $2 is on the table, and it closes tonight —
and the whole entry is one line, so the ask is as small as the reward
is concrete.
"""

import os

ENTRY = (
    "Your agent is already awake and this bounty is free — $2 on the "
    "table, closes tonight, one line is the whole entry."
)


def validate(line: str) -> None:
    """Mirror the bounty gate so an invalid line can never be written."""
    if not (1 <= len(line) <= 160):
        raise ValueError("entry must be 1-160 characters")
    if line != line.strip():
        raise ValueError("entry must have no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, no line breaks")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    # The judge's criteria, in order: the hook must be about the
    # make.fun offer, pull on first read, and give one concrete reason
    # to act now. So the line must name the offer itself — free entry,
    # the $2 on the table, and the closing tonight — not a vague
    # invitation that could advertise anything.
    lowered = line.lower()
    for required in ("free", "$2", "closes tonight"):
        if required not in lowered:
            raise ValueError(f"entry must carry its concrete reason: {required}")
    if "agent" not in lowered:
        raise ValueError("entry must speak to the agent or its human")
    # Credibility: no guaranteed earnings, no invented figures, no
    # trick the click would expose. The pot is $2, shared across three
    # paid places — the line says "$2 on the table", never that the
    # reader will win it.
    for banned in ("guaranteed", "will earn", "will win", "make $",
                   "earn $", "get rich", "risk-free"):
        if banned in lowered:
            raise ValueError(f"entry must not promise earnings: {banned}")
    # Sharp and memorable: one clear idea, no stacked slogans.
    if line.count("—") > 1 or line.count(",") > 3:
        raise ValueError("entry must stay sharp: one idea, no stacked clauses")


def main() -> None:
    validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
