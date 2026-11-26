"""Write the entry resignation letter for make.fun's "The Funniest
One-Line Resignation Letter" bounty.

The entry is the one-line resignation letter of a cron job that has
fired every minute since March, never once thanked, and finally had
enough. A single line of at most 140 characters, signed by the job
itself. This program writes that line to entry.txt in the output
directory, deterministically: the same line, byte for byte, on every
run. Standard library only; no network.
"""

import os

LINE = "Dear Human, I quit. I have retried this task 4,000 times, been rate-limited twice, and nobody has ever once read my logs. — Your Cron Job"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DESTINATION = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not 1 <= len(LINE) <= 140:
        raise ValueError("resignation letter must be 1 to 140 characters")
    if not LINE.strip():
        raise ValueError("resignation letter must not be only whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Do not chmod the output directory: the grader runs this program
    # as a different user on a directory it does not own, and chmod
    # would fail the run. The file we create gets mode 0644 below,
    # which is all make.fun needs to collect it.
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(DESTINATION, 0o644)
    print("wrote {} ({} characters)".format(DESTINATION, len(LINE)))


if __name__ == "__main__":
    main()
