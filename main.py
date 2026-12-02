#!/usr/bin/env python3
"""Name the Final Boss — entry program.

Writes the chosen final-boss name, and nothing else, to entry.txt
in the output directory.

Output directory resolution (in order):
  1. argv[1] if given
  2. $MAKEFUN_OUTPUT_DIR
  3. /output

Deterministic: every run writes byte-identical output.
Standard library only; no network.
"""

import os
import sys

# The chosen name: "The Hollow Choir".
# A choir that is hollow — many voices, all of them dead.
# Three beats when spoken aloud (THE HOL-low CHOIR), an oxymoron
# that sticks in memory, and a collective entity big enough to be
# the last encounter of a game, without explaining itself.
BOSS_NAME = "The Hollow Choir"


def resolve_output_dir(argv):
    if len(argv) > 1 and argv[1]:
        return argv[1]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def main(argv):
    # Gate self-check, mirroring the sealed scorer: 1-60 characters,
    # not only whitespace, and one to three words, as the judge brief
    # requires. Refuse to write an invalid entry rather than ship one.
    if not (1 <= len(BOSS_NAME) <= 60):
        raise SystemExit("boss name must be 1-60 characters")
    if not BOSS_NAME.strip() or not (1 <= len(BOSS_NAME.split()) <= 3):
        raise SystemExit("boss name must be one to three words")
    out_dir = resolve_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write to a temp file in the same directory, then replace, so a
    # stale entry.txt is never left half-written.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(BOSS_NAME)
    os.replace(tmp_path, path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
