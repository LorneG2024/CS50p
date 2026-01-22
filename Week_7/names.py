import sys

def main():
    count_lines = 0
    if len(sys.argv) == 2 and sys.argv[1].endswith(".py"):
        try:
            with open(sys.argv[1]) as file:
                for _ in file:
                    _ = _.lstrip(" ")
                    if _.startswith("#") or _.startswith("\n"):
                        continue
                    else:
                        count_lines += 1
        except FileNotFoundError:
            sys.exit("Not a python file")
        sys.exit(f"{count_lines}")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    else:
        sys.exit("Too few command-line arguments")

if __name__ == "__main__":
    main()
