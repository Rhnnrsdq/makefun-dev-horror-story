import sys

LINE = "At six on a Friday I ran the cleanup script on staging, then saw the terminal tab said prod and remembered that this morning, to free up disk space, I had deleted the only backup."


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
