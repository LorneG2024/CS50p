import sys

def main():
    string_input = input("Fraction: ")
    fuel_level_int = convert(string_input)
    convert_gauge = gauge(fuel_level_int)
    print(convert_gauge)

# copied from number example
# this will check that the user input is ints and not values
def convert(prompt):
    x, slash, y = prompt.partition("/")
    if x.isalpha() or y.isalpha():
            raise ValueError
    elif int(y) == 0:
        raise ZeroDivisionError
    elif x.isdigit() & y.isdigit() & (int(x) <= int(y)):
        numer_int = int(x)
        denom_int = int(y)
        fuel_perc = numer_int / denom_int * 100
        fuel_perc = round(fuel_perc)
        return fuel_perc
    else:
        raise ValueError

def gauge(perc):
    if perc >= 99:
        return "F"
    elif perc <= 1:
        return "E"
    else:
        return str(perc) + "%"

#also copied over for main to work as i am told
if __name__ == "__main__":
    main()
