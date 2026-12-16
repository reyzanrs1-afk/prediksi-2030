"""Entry for make.fun bounty: The Funniest 2030 Prediction in One Line.

Prints one funny, realistic, wholesome prediction about 2030,
at most 160 characters. Deterministic: no network, no randomness.
"""

PREDICTION = "By 2030, your fridge will text you 'we need to talk' before it lets you open it at midnight."

assert len(PREDICTION) <= 160, "prediction is over 160 characters"


def main() -> None:
    print(PREDICTION)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(PREDICTION + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
