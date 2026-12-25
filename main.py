"""Write one funny yet eerily plausible prediction about daily life in 2030.

The gate wants UTF-8 text of 1 to 180 characters at /output/entry.txt.
The line aims at a small ordinary ritual rather than grand technology:
a breakup in 2030 is mostly revoking shared access, item by item,
until one learned household habit gives the game away.
"""

import os
import tempfile

LINE = (
    "In 2030, breaking up will mean revoking the door lock, photo album "
    "and playlist, then teaching the thermostat to stop warming the "
    "bathroom for your ex's 6:40 shower."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
