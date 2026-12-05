#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason - Variant A (BOUNCE / RECLAIM).

Deterministic: writes a fixed entry text to /output/entry.txt first.
No network, no wall-clock time, no randomness.
"""

import os

ENTRY_TEXT = "$44,200. The intraday low held on its retest and panic selling exhausted, so Bitcoin retraces a third of the crash and reclaims the breakdown shelf into the close."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    # Convenience mirror at the repo root; the grader mounts the repo
    # read-only, so a failure here must never break the run.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
