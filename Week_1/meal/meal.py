def main():
    x = input("What time is it? ")
    y = convert(x)
    if 7 <= y <= 8:
        print("breakfast time")
    elif 12 <= y <= 13:
        print("lunch time")
    elif 18 <= y <= 19:
        print("dinner time")

def convert(time):
    if time.endswith("p.m."):
        clock, pm = time.split()
        hours, minutes = clock.split(":")
        hours = int(hours)
        minutes = int(minutes)
        x = hours + 12
        c = minutes / 60
        d = x + c
        return d
    elif time.endswith("a.m."):
        clock, am = time.split()
        hours, minutes = clock.split(":")
        hours = int(hours)
        minutes = int(minutes)
        c = minutes / 60
        e = hours + c
        return e
    else:
        hours, minutes = time.split(":")
        hours = int(hours)
        minutes = int(minutes)
        a = minutes / 60
        b = hours + a
        return b

if __name__ == "__main__":
    main()
