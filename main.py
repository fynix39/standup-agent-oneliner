"""Standup status one-liner for an AI agent.

Writes a single status line (shipped / today / blocker) to
/output/entry.txt, where the make.fun gate reads it.
"""

LINE = (
    "Shipped the parser and deleted 3,000 lines I wrote yesterday. "
    "Today: rewriting them. Blocker: past-me left no notes, only confidence."
)


def main() -> None:
    # Gate: UTF-8 text of 1..160 characters, not only whitespace.
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError(f"status line must be 1..160 chars, got {len(LINE)}")
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
