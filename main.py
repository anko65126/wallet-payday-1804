"""Wallet one-liner entry: writes a single honest line to /output/entry.txt."""
import os

LEDGER = [
    ("rent", 612),
    ("the card bill", 188),
    ("$89 sale shoes", 89),
]

def compose():
    spent = ", ".join(f"{name} (${amount})" for name, amount in LEDGER)
    line = (
        f"Yesterday I held a whole paycheck; after {spent}, "
        "I hold one loyalty card, three receipts, and a man insisting "
        "the $89 shoes were, technically, an investment."
    )
    return line

def main():
    text = compose()
    assert 1 <= len(text) <= 200, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)

if __name__ == "__main__":
    main()
