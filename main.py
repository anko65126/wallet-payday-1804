"""Entry program: the wallet speaks, one line, to /output/entry.txt."""
import os
from pathlib import Path

BILLS = {"rent": 612, "card bill": 188, "sale shoes": 89}

def wallet_line():
    items = ", ".join(f"{name} ${amount}" for name, amount in BILLS.items())
    return (
        f"Payday me had plans; after {items}, I am a loyalty card, "
        "three receipts, and a man insisting $89 shoes were an investment."
    )

def main():
    line = wallet_line()
    assert 1 <= len(line) <= 200
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(line, encoding="utf-8")

if __name__ == "__main__":
    main()
