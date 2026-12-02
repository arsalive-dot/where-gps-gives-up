#!/usr/bin/env python3
"""Where the GPS Finally Gives Up.

Writes the one line a navigation device says out loud at the moment
it gives up on the driver, to /output/entry.txt.
"""

import os
import stat

LINE = (
    # The gate allows 1-200 characters; this line uses 173 (86.5%).
    "You ignored eleven turns, three roundabouts and my last shred of "
    "dignity, and now we are parked in a field with a cow judging us "
    "both. I quit. The cow can take it from here."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
