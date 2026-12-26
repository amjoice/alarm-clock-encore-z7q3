"""The alarm clock's official excuse note, in its own voice."""

import os

# Drafts sparred: terms-and-conditions snooze (stock), hostage negotiation
# (long), checking-he-is-alive every nine minutes (funny but familiar),
# snooze promoted to manager (sharp, generic). Winner: applause/encore --
# fresh image, clock owns the blame, payoff lands on the last clause.
EXCUSE = (
    "I rang at seven, he hit snooze like applause, so I took a bow "
    "and gave an encore in his dreams \u2014 please excuse us both."
)


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as note:
        note.write(EXCUSE)


if __name__ == "__main__":
    write_entry()
