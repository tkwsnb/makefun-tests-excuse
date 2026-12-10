from pathlib import Path

SETUP = "I didn't run the tests, I ran a simulation in my head where they all passed"
PUNCHLINE = "and I trusted it because it agreed with me."
ENTRY = ", ".join((SETUP, PUNCHLINE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
