def main():
    height = get_int("Height: ")
    pyramid(height)

def pyramid(n):
    for i in range(n):
        print("#" * (i + 1))


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            pass

if __name__ == "__main__":
    main()
