import os

ENTRY = "At 3%, I'm dying so you could watch a stranger reorganize his fridge; hope you memorized the way home."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
