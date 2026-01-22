import sys
import csv

def main():
    if len(sys.argv) == 3 and sys.argv[1].endswith(".csv"):
        try:
            with open(sys.argv[1], "r") as file, open(sys.argv[2], "w", newline='') as csvfile:
                hogwartswriter = csv.writer(csvfile, delimiter=',')
                hogwartswriter.writerow(['first', 'last', 'house'])
                for row in file:
                    if row.startswith("name"):
                        continue
                    else:
                        # this needs to take the rows and split them into 3
                        row = row.strip().replace('"','').replace(" ","")
                        _ = row.split(",")
                        _[0], _[1], _[2] = _[1], _[0], _[2]
                        hogwartswriter.writerow(_)
        except FileNotFoundError:
             #sys.exit()
            sys.exit(f"Could not read {sys.argv[1]}")

    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    else:
        sys.exit("Too few command-line arguments")

# opens and writes list of lists of Last, First, House to First, Last, House


if __name__ == "__main__":
    main()
