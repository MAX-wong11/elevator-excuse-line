import os

ENTRY = (
    "I stopped between 6 and 7 because 7B jabs my button three times, "
    "then takes the stairs to feel superior. Let him."
)


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        print(ENTRY)


if __name__ == "__main__":
    main()
