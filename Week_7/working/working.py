import re
def main():
    print(convert(input("Hours: ")))


def convert(s):
    # this doesnt match on any hr greater than 12 and any min greater than 59
    if time := re.search(r"(\d?[0-2]?):?([0-5][0-9])? (AM|PM) to (\d?[0-2]?):?([0-5][0-9])? (PM|AM)", s):
        first_hr = time.group(1)
        first_min = time.group(2)
        time_slot1 = time.group(3)
        second_hr = time.group(4)
        second_min = time.group(5)
        match time_slot1:
            case "AM":
                if int(first_hr) == 12:
                    first_hr = 0
                else:
                    first_hr = int(first_hr)
                    second_hr = int(second_hr) + 12
                if first_min == None:
                    first_min = "00"
                else:
                    first_min = int(first_min)
                if second_min == None:
                    second_min = "00"
                else:
                    second_min = int(second_min)

                return f"{first_hr:02}:{first_min:02} to {second_hr:02}:{second_min:02}"
            case "PM":
                if int(second_hr) == 12:
                    second_hr = 0
                    first_hr = int(first_hr) + 12
                else:
                    first_hr = int(first_hr) + 12
                    second_hr = int(second_hr)
                if first_min == None:
                    first_min = "00"
                else:
                    first_min = int(first_min)
                if second_min == None:
                    second_min = "00"
                else:
                    second_min = int(second_min)

                return f"{first_hr:02}:{first_min:02} to {second_hr:02}:{second_min:02}"

    else:
        raise ValueError



if __name__ == "__main__":
    main()
