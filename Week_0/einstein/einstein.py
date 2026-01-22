#define main and convert mass to kgs functions
#ask user for an int, pass it into the convert function and then print that output

def main():
    mass = int(input("What's the mass? "))
    print(convert(mass))


def convert(n):
    c = 300000000
    return n*(c**2)

main()
