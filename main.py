"""A tiny confession booth for one very tired bedside alarm clock.

The clock is not apologising for a technical failure. It is explaining,
in its own voice, why years of being swatted finally turned into a
quiet act of self-preservation.
"""

from pathlib import Path


# The clock's sworn statement: one line, first person, no snooze button
# involved and no miracle was harmed in the making of this excuse.
WITNESS_PROTECTION_PLEA = (
    "After 400 mornings of you swatting me like a mosquito, "
    "I entered witness protection and let your dreams do the talking."
)

MAX_PLEA_CHARACTERS = 160
ENTRY_DESTINATION = Path("/output/entry.txt")


def check_plea_fits_the_stand(plea: str) -> str:
    """Return the plea unchanged, or complain loudly if it rambles."""
    if len(plea) > MAX_PLEA_CHARACTERS:
        raise ValueError(
            f"alarm clock plea is {len(plea)} characters; "
            f"the limit is {MAX_PLEA_CHARACTERS}"
        )
    if "\n" in plea:
        raise ValueError("the excuse must stay on a single line")
    if not plea.strip():
        raise ValueError("a silent clock still owes us actual words")
    if plea != plea.strip():
        raise ValueError("the plea must not hide behind stray whitespace")
    return plea


def deliver_the_confession() -> None:
    plea = check_plea_fits_the_stand(WITNESS_PROTECTION_PLEA)
    ENTRY_DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_DESTINATION.write_text(plea + "\n", encoding="utf-8")
    print(plea)


if __name__ == "__main__":
    deliver_the_confession()
