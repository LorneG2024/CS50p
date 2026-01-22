# There should be 2 outputs depending on user input
# output if they only enter 9/8/1636 or September 8, 1636
# print(year,month,day, sep="-")

# we are taking in MM - DD - YYYY
# need to make it YYYY-MM-DD

# we have a list of months to help compare user input
months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
while True:
    try:
        old_format = input("Date: ").strip(" ")
    except ValueError:
        pass
    except KeyError:
        pass
    except EOFError:
        print()
        break
    # this below checks if its September or Sept, if not goes to elif
    # this is for September 6, 1636 inputs and regects September 6 1636 hint no comma
    if "," in old_format:
        comma_removed =  old_format.replace(",", " ")
        month_check = comma_removed.split()
        if month_check[0] in months:
            index_loc = month_check[0]
            m = int(months.index(index_loc) + 1)
            y = int(month_check[2])
            d = int(month_check[1])
            if m <= 12 & 31 >= d:
                print(f"{y}-{m:02}-{d:02}")
                break
            else:
                pass
        else:
            pass

# this is to check if the format is 5/6/1656 if not pass
    elif "/" in old_format:
        if old_format[0].isnumeric():
            split_list = old_format.split('/')
            m = int(split_list[0])
            y = int(split_list[2])
            d = int(split_list[1])
            if m <= 12 & 31 >= d:
                print(f"{y}-{m:02}-{d:02}")
                break
            else:
                pass
        else:
            pass
    else:
        pass
