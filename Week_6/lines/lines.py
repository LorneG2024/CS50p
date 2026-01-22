import sys

def main():
    count_lines = 0

    if len(sys.argv) == 2 and sys.argv[1].endswith(".py"):
        try:
            with open(sys.argv[1]) as file:
                for _ in file:
                    _ = _.strip()
                    if not (_.startswith("#") or  _ == ""):
                        count_lines += 1

        except FileNotFoundError:
            sys.exit("File does not exist")

        print(count_lines)

    elif not sys.argv[1].endswith(".py"):
        sys.exit("Not a Python file")

    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    else:
        sys.exit("Too few command-line arguments")

if __name__ == "__main__":
    main()
