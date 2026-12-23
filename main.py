import os

LINE = (
    "I kept your left navy sock on delicates, the one with the hole — "
    "you left wet towels rotting in me for two days, so call it rent."
)


def main():
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
