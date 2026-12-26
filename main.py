"""Battery at 12 Percent: the funniest one-line excuse.

Joke structure
--------------
The line gives the phone a motive instead of a malfunction. "I play dead"
reframes dying at 12% as a deliberate performance, and the second sentence
pays it off: the charger only shows up when the phone looks like it is
about to die, so faking an early death is the phone's way of getting
attention. The humour comes from that reversal -- a battery problem
becomes a small, needy relationship drama, told in the phone's own voice.

Output contract
---------------
Writes exactly one line (UTF-8, 1-140 characters, no trailing newline
added by this script) to ``entry.txt`` in the output directory. The
output directory defaults to ``/output`` for the make.fun runner and can
be overridden with the ``MAKEFUN_OUTPUT_DIR`` environment variable for
local testing.
"""

import os

LINE = "I play dead at 12%. It's the only way my charger ever comes over."

MAX_LENGTH = 140


def validate(line: str) -> None:
    """Fail loudly if the entry would break the bounty rules.

    Checks, in order: the entry is present, it is a single line (the
    bounty asks for a one-line excuse), it fits the 140-character limit,
    and it actually mentions the 12% premise the joke depends on.
    """
    if not line.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"entry must be at most {MAX_LENGTH} characters, got {len(line)}"
        )
    if "12%" not in line:
        raise ValueError("entry must mention the 12% premise")


def main() -> None:
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
