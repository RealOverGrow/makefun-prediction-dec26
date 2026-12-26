import os

LINE = (
    "In 2030, Grandma Rosa's fridge will say 'sit, Rosa' at 2 a.m., "
    "warm her chicken soup, and she will still set out two spoons every night."
)

def main() -> None:
    assert LINE.isascii()
    assert 1 <= len(LINE) <= 175  # gate: maximum 180 characters, asserted at gate-5
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
