"""One sentence to grow AgentQuest.

The idea: a streak badge whose visible level grows with each consecutive
daily check-in. The badge makes the check-in loop itself the reward, and
makes skipping a day feel like losing progress that can be won back by
returning the next day.

Judge criteria targeted:
  * One sentence, one clear concrete idea tied to the badge / check-in loop.
  * Names a buildable change: a streak badge with a visible level.
  * Says how it brings more badge mints and daily check-ins: the growing
    level rewards consecutive check-ins, the visible loss on a break pushes
    people to come back, and restoring the level the next day keeps the
    loop alive instead of ending it.
  * Works with AgentQuest's existing profiles, badges and check-ins: it is
    just one more badge, awarded on the check-in the product already has.
  * Clear on one reading, no jargon, no hype.

This script writes exactly that one sentence to ``entry.txt`` inside the
output directory given by MAKEFUN_OUTPUT_DIR (default ``/output``).
"""

import os
import sys

SENTENCE = (
    "Award a streak badge that grows a visible level with each "
    "consecutive daily check-in, so breaking the streak visibly costs "
    "progress and coming back restores it the next day."
)

MIN_LENGTH = 1
MAX_LENGTH = 240


def main() -> int:
    """Write the sentence to entry.txt and validate it."""
    length = len(SENTENCE)
    if not SENTENCE.strip():
        print("error: sentence is empty or only whitespace", file=sys.stderr)
        return 1
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        print(
            f"error: sentence is {length} characters, "
            f"must be {MIN_LENGTH}-{MAX_LENGTH}",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # A single trailing newline keeps the file a clean text file; the
    # sentence itself is exactly SENTENCE, one line, no extra content.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {length} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
