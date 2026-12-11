#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe — make.fun bounty entry (program/v1).

Writes the full home fragrance recipe to /output/entry.txt:
an original inspired-by formula with proportions, maceration,
dilution to wearable strength and application/storage notes.
Deterministic: the same text on every run, no network, no input.
"""

import os
import stat

ENTRY = "Inspired-by Baccarat Rouge 540 - home EDP (30ml, about 20% concentrate)\n\nConcentrate (6ml): ambroxan 1.2g, ethyl maltol 0.6g, saffron infusion 0.8ml, jasmine absolute 0.4ml, fir balsam 0.5ml, cedarwood 0.6ml, benzoin 0.5ml, ambrette seed 0.3ml, oakmoss 0.2ml, hedione 0.9ml.\nMacerate in 24ml perfumer's alcohol (190 proof) in a dark glass bottle. Shake daily; rest 4 weeks at 18-22C.\nDilute: add 6ml distilled water for about 17% EDP strength. Chill 48 hrs, then filter through a coffee filter.\nApply 2 sprays to warm skin (wrists, neck); lasts 8-10 hrs. Store cool and dark; keeps 12 months. Patch-test first: saffron and oakmoss can irritate sensitive skin."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def _write_atomic(path: str, text: str) -> None:
    """Write text to path atomically: temp file, fsync, chmod, rename.

    A reader never sees a half-written entry.txt, and a crash mid-write
    leaves the previous complete file in place. The grader collects the
    output as another user, so the file stays world-readable.
    (Never chmod /output itself: the grader mounts it owned by root and a
    chmod of it fails with EPERM, which exits the run with code 1.)
    """
    tmp_path = path + ".tmp"
    try:
        with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    assert 1 <= len(ENTRY) + 1 <= 1000, f"entry file is {len(ENTRY) + 1} chars, must be 1-1000"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    _write_atomic(OUTPUT_PATH, ENTRY + "\n")


if __name__ == "__main__":
    main()
