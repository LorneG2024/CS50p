import sys

def main():
    x = input("What is the file path? ")
    a = ["1"]
    a.append(x)
    z = file_import(a, ".csv")
    print(z)

def file_import(args, extension):
    holder_list = []
    if len(args) == 2 and args[1].endswith(extension):
        try:
            with open(args[1]) as file:
                for row in file:
                    row = row.strip()
                    a = row.split(",")
                    holder_list.append(a)
                return holder_list

        except FileNotFoundError:
            sys.exit("File does not exist")

    elif not args[1].endswith(extension):
        sys.exit(f"Not a {extension} file")

    elif len(args) > 2:
        sys.exit("Too many command-line arguments")

    else:
        sys.exit("Too few command-line arguments")

if __name__ == "__main__":
    main()
