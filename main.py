"""Three-word outage alert entry for a make.fun bounty."""

import os

ALERT = (
    "Deploy Summoned Demons "
    "(rollback arrived in a fake moustache, then paged us twice)"
)
CAP = 140


def emit() -> None:
    """Write the alert where the judge reads it."""
    assert ALERT.strip() == ALERT and "  " not in ALERT
    assert "\n" not in ALERT and "\r" not in ALERT
    assert len(ALERT) <= CAP, len(ALERT)
    headline, _, reason = ALERT.partition(" (")
    assert len(headline.split()) == 3, headline
    assert reason.endswith(")") and len(reason) > 2
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ALERT)


if __name__ == "__main__":
    emit()
