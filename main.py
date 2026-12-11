import os

ENTRY = "Earth: five stars for the oceans, but the tenants leave every light on and argue with the thermostat all night. - The Moon"

MAX_CHARS = 140


def validate(text):
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry is {len(text)} chars, limit is {MAX_CHARS}")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
