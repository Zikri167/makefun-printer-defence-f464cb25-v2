#!/usr/bin/env python3
"""Write the printer's one-line defence to the entry file."""

from pathlib import Path

ENTRY = 'I jammed on purpose. The document called me "the old printer" in paragraph two.'


def _write_exact(path: Path, payload: bytes) -> None:
    """Create parent folders as needed and write payload unchanged."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)


def main() -> None:
    # Encode once so the file is exactly the entry plus one newline,
    # with no platform newline translation.
    payload = (ENTRY + "\n").encode("utf-8")
    preferred = Path("/output/entry.txt")
    try:
        _write_exact(preferred, payload)
    except OSError:
        # /output is unavailable or read-only in some sandboxes;
        # fall back to an entry.txt beside this script.
        _write_exact(Path(__file__).resolve().parent / "entry.txt", payload)


if __name__ == "__main__":
    main()
