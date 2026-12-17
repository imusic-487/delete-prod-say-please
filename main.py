"""Leave one polite note after a very impolite accident.

The program is deterministic and uses only the standard library. It writes
a single line to the make.fun output directory when one is provided, to
/output otherwise, and falls back to a repository-relative location only
if writing there raises OSError.
"""

import os
from pathlib import Path

# The apology owns the blunder outright, asks permission to help undo it,
# and lets the tiny courtesies (coffee, the corner) carry the comedy
# against the size of the disaster.
LINE = (
    "I'm terribly sorry: I deleted production by mistake, entirely my "
    "fault; please let me help restore every row, fetch coffee, and sit "
    "in the corner until the backups forgive me."
)


def candidate_paths() -> list[Path]:
    """Return output locations in the order they should be attempted."""
    paths: list[Path] = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        paths.append(Path(output_dir) / "entry.txt")
    else:
        paths.append(Path("/output/entry.txt"))
    here = Path(__file__).resolve().parent
    paths.append(here / "output" / "entry.txt")
    paths.append(here / "entry.txt")
    return paths


def main() -> None:
    last_error: OSError | None = None
    for path in candidate_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(LINE, encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    if last_error is not None:
        raise last_error


if __name__ == "__main__":
    main()
