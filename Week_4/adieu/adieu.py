import inflect

p = inflect.engine()

names = []

while True:
    try:
        name = input("Name: ").strip().capitalize()
    except KeyError:
        pass
    except EOFError:
        print()
        break
    names.append(name)


mylist = p.join((names))
print("Adieu, adieu, to",mylist)
