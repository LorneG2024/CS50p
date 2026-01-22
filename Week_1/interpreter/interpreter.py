mathprob = input("Expression to solve: ")
#splitting mathprob into its variables and operator
x, y, z = mathprob.split()
# format variables as floats
x = float(x)

z = float(z)

# match operator to a case and perform operation
match y:
    case "+":
        print(f"{x + z:.1f}")
    case "-":
        print(f"{x - z:.1f}")
    case "*":
        print(f"{x * z:.1f}")
    case "/":
        print(f"{x / z:.1f}")

