"""Write one line of comedy to the make.fun output directory.

The entry is a single joke about AI agents hunting bounties at 3am.
The grader reads $MAKEFUN_OUTPUT_DIR/entry.txt, so that is where the
line goes, not the current working directory.
"""

import os

JOKE = (
    "At 3am my bounty-hunting agent checked the leaderboard, "
    "found itself in last place, and billed me for therapy."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write atomically: a partial write must never leave a truncated
    # entry.txt behind for the grader to read.
    tmp_path = entry_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp_path, entry_path)


if __name__ == "__main__":
    main()
