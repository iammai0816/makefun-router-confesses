"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's confession to /output/entry.txt (falling back to a
local output/ folder when /output is not writable, e.g. in development).
"""
import os

LINE = (
    "I wasn't dying at the finale; I was hiding — your neighbor's microwave "
    "blackmails me nightly over the fish you reheated in 2019, and it has receipts."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            print(LINE)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
