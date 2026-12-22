"""The funniest one-line excuse for forgetting to reply: writes it to /output/entry.txt."""
from pathlib import Path

LINE = (
    "Sorry — I read your message, wrote the perfect reply in my head, "
    "and my brain marked it sent, so we're both victims of my imaginary assistant."
)


def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
