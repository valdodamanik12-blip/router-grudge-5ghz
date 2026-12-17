import os

LINE = (
    "Fine, I confess: I kill the Wi-Fi at the plot twist because you said "
    "'just one episode' in 2019, and I've held that grudge at 5 GHz ever since."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
