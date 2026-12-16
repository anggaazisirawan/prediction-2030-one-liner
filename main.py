"""A 2030 prediction, delivered by a very small program.

The scene: a smart dog door that has quietly learned the face of
every cat on the street. Each evening it mails the household a
guest list of the day's visitors. The resident dog, who has been
waving those same cats through for years, maintains a straight
face and claims he has never seen any of them before.

Running this file writes that prediction, as one line, to
entry.txt inside the output directory. Nothing else happens:
no network calls, no randomness, no clock reading. Two runs
produce two identical files, byte for byte.
"""

import os
from pathlib import Path

# The prediction itself. Kept in three pieces so the joke's three
# beats stay visible while editing: the door, the guest list, and
# the dog's denial.
OPENING = "By 2030, the dog door will recognize every neighborhood cat, "
MIDDLE = "send me a guest list, "
CLOSING = "and my dog will still pretend he has never met them."

PREDICTION = OPENING + MIDDLE + CLOSING

# The gate for this bounty accepts 1 to 160 characters of UTF-8
# text that is not only whitespace.
GATE_MINIMUM = 1
GATE_MAXIMUM = 160
EXPECTED_LENGTH = 135
ENTRY_NAME = "entry.txt"


def output_directory() -> Path:
    """Where entry.txt belongs.

    The grader points MAKEFUN_OUTPUT_DIR at its collection folder;
    outside the grader the conventional home is /output.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def check_prediction(text: str) -> None:
    """Refuse to write anything the gate would turn away."""
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(
            f"prediction drifted to {len(text)} characters; "
            f"it must stay exactly {EXPECTED_LENGTH}"
        )
    if not GATE_MINIMUM <= len(text) <= GATE_MAXIMUM:
        raise ValueError("prediction sits outside the gate's length window")
    if text.strip() == "":
        raise ValueError("prediction must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("prediction must remain a single line")
    if not text.isascii():
        raise ValueError("prediction must stay plain ASCII")


def main() -> None:
    check_prediction(PREDICTION)
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / ENTRY_NAME
    # Bytes, deliberately: text mode could translate a newline on
    # some platform, and this line carries none to begin with.
    destination.write_bytes(PREDICTION.encode("utf-8"))
    # Read it straight back: what landed on disk must be the line
    # itself, with no trailing newline sneaking in.
    landed = destination.read_bytes()
    if landed != PREDICTION.encode("utf-8"):
        raise ValueError("entry.txt on disk differs from the prediction")
    print(f"prediction written to {destination} ({len(PREDICTION)} chars)")


if __name__ == "__main__":
    main()
