"""
Deterministic offline entry for make.fun bounty:
Last Words at One Percent.
Prints a single-line English dying last words from a 1% phone battery to stdout.
Zero external dependencies, zero network access.
"""

LAST_WORDS = "Tell my charger... we were three feet apart every night... and you chose Reels. You did that. Not me."


def main() -> int:
    print(LAST_WORDS)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
