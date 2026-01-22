def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")

def dollars_to_float(d):
    # need to remove the $ in the text
    a = d.replace("$", " ")
    b = float(a)
    return round(b, 1)

def percent_to_float(p):
    # need to remove the % in the text
    c = p.replace("%", " ")
    d = float(c)/100
    return round(d, 2)



main()
