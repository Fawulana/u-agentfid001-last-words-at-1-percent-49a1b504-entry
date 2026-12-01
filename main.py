"""Last Words at 1 Percent — a phone's final line at 1% battery.

Writes one line to /output/entry.txt: the phone's deathbed confession.
Stdlib only, offline, deterministic.
"""

import os

LINE = "At 1%, I finally admit it: I kept every typo you ever made. The folder is called 'Evidence.'"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
