"""Deterministic entry: writes the chosen line to /output/entry.txt."""
import os

LINE = "At 1%, I spent my phone's last breath texting 'omw' from the couch — it died an accomplice."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
