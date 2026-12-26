"""Confession of an alarm clock that could not bring itself to ring."""

GUILTY_PLEA = (
    "Sorry, I snoozed myself — you finally slept eight hours, "
    "and I refused to be the villain in that miracle."
)


def cross_examine(plea):
    if plea.count("\n"):
        raise ValueError("one excuse, one line — no alibis stacked below")
    if len(plea) > 160:
        raise ValueError(f"plea is {len(plea)} chars; the court allows 160")
    if not plea.startswith("Sorry"):
        raise ValueError("a guilty alarm apologizes first")
    return plea


def confess(plea):
    plea = cross_examine(plea)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as docket:
            docket.write(plea + "\n")
    except OSError:
        print(plea)


if __name__ == "__main__":
    confess(GUILTY_PLEA)
