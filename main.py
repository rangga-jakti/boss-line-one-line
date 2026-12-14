import os

LINE = (
    "You asked for a status update at 10:05, 10:22, and 10:41 a.m. "
    "Monday: I can either finish the board deck or narrate every "
    "keystroke live."
)


def main():
    """Validate the one-line boss message, then write it unchanged.

    The timestamp order check keeps the escalation sequence intact, and the
    closing check pins the either/or contrast the line depends on.
    """
    assert isinstance(LINE, str) and LINE == LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200
    positions = []
    for timestamp in ("10:05", "10:22", "10:41"):
        assert timestamp in LINE, timestamp
        positions.append(LINE.index(timestamp))
    assert positions == sorted(positions)
    assert "either finish the board deck or" in LINE
    assert "narrate every keystroke live" in LINE

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
