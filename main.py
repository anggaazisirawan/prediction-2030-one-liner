"""The Funniest 2030 Prediction in One Line — make.fun entry.

The program writes a single one-line prediction about 2030 to
/output/entry.txt. By then the dog door will know every cat on
the street by name and send its owner a guest list; the dog,
who has been letting them all in for years, will still pretend
he has never met them.

Standard library only, no network, deterministic: the same line
is written on every run.
"""

import os

LINE = (
    "By 2030, the dog door will recognize every neighborhood cat, "
    "send me a guest list, and my dog will still pretend he has "
    "never met them."
)

OUTPUT_FILENAME = "entry.txt"
MAX_CHARS = 160
EXPECTED_CHARS = 135


def resolve_output_dir() -> str:
    """Output directory: $MAKEFUN_OUTPUT_DIR when set, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    text = LINE
    if len(text) != EXPECTED_CHARS:
        raise ValueError(f"line must stay {EXPECTED_CHARS} chars, got {len(text)}")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    # Plain ASCII only: the character count the gate sees is then
    # exactly the byte count, with no encoding surprises.
    if not text.isascii():
        raise ValueError("line must be plain ASCII")

    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    # Write bytes, not text: no newline translation can ever alter
    # the line, on any platform the harness runs on.
    payload = text.encode("utf-8")
    with open(output_path, "wb") as f:
        f.write(payload)

    # Verify the file on disk is byte-exact: the same line, no
    # trailing newline.
    with open(output_path, "rb") as f:
        written = f.read()
    if written != payload:
        raise ValueError("output file does not match the line exactly")

    print(f"wrote {output_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
