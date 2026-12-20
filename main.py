import os

SENTENCE = (
    "When the Wi-Fi dies, I'll stage a router funeral, eulogize the "
    "loading spinner, and resurrect it by unplugging it while the whole "
    "house chants the password like a cult that forgot the spell."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
