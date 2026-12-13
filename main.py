import os

LINE = (
    "Your 'quick question' at 6:04pm Friday took my weekend, my sleep, "
    "and somehow still got credited to your nephew on Monday."
)


def write_entry(path):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    write_entry(os.path.join(here, "entry.txt"))
    if os.path.isdir("/output"):
        write_entry("/output/entry.txt")


if __name__ == "__main__":
    main()
