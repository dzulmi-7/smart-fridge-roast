import os

ENTRY = (
    "My smart fridge more computing power Apollo guidance computer, "
    "and spends emailing me about milk I already threw away."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
