#!/usr/bin/env python3
"""Emit the router's own one-line excuse for dropping the connection.

The line is written from the router's point of view and stacks three
concrete, router-specific irritations -- the neighbour's microwave
screaming on 2.4 GHz, dozens of devices all reconnecting at once, and
a smart fridge demanding an update -- before landing on the blink of
the red light as the punchline. One line, English, well under the
200-character gate.
"""

from pathlib import Path

# Second pass on the wording: "took early retirement" gives the router
# a personality and a quotable closer, and the semicolon keeps the
# excuse sounding like one breathless confession rather than a list.
EXCUSE = (
    "I didn't drop you; I blinked red twice at your microwave, "
    "47 devices and a fridge begging for updates, then took early retirement."
)


def write_entry(text: str) -> Path:
    """Write `text` to /output/entry.txt, falling back to the cwd.

    The harness mounts /output; when running locally that directory may
    not be writable, so fall back to entry.txt beside the program
    instead of crashing.
    """
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")

    candidates = [Path("/output/entry.txt"), Path("entry.txt")]
    last_error: OSError | None = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError as exc:  # /output missing or read-only locally
            last_error = exc
    raise RuntimeError("could not write entry.txt anywhere") from last_error


def main() -> None:
    write_entry(EXCUSE)


if __name__ == "__main__":
    main()
