import os

LINE = (
    "I held $2,140 on Friday; by Saturday rent took $1,150, the card $612, "
    "and you bought $89 shoes 'because they were on sale,' so I now contain "
    "one loyalty card, three receipts, and optimism."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
