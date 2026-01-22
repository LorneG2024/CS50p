
def main():
    fraction = get_fraction("Fraction: ")
    if fraction >= 99:
        print("F")
    elif fraction <= 1:
        print("E")
    else:
        print(str(fraction) + "%")




# copied from number example
# this will check that the user input is ints and not values
def get_fraction(prompt):
    while True:
        try:
            string_input = input(prompt)
            numerator, x, denominator = string_input.partition("/")
            if numerator.isdigit() & denominator.isdigit() & (int(numerator) <= int(denominator)):
                numer_int = int(numerator)
                denom_int = int(denominator)
                fuel_perc = numer_int / denom_int * 100
                fuel_perc = round(fuel_perc)
                return fuel_perc
            else:
                pass
        except (ValueError, ZeroDivisionError):
            pass


#also copied over for main to work as i am told
if __name__ == "__main__":
    main()
