# validate plates
# numbers cannot be used in the middle, come at the end,

def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

# this uses all functions to check if plate is valid or not
def is_valid(s):
    # checks if min 2 and max 6 length, and if its alphabet and numbers only
    # checks if the first 2 are letters and not numbers
    if check_length(s) & start_letters(s) & digit_check(s) & check_zero_location(s):
        return True
    else:
        return False


# checks if max length of string is 6 characters and a min of 2
def check_length(s):
    x = len(s)
    if 2 <= x <= 6:
        return True
    else:
        return False


# checks if the starting letters are numbers or not
def start_letters(s):
    if s[0:1].isalpha():
        return True
    else:
        return False

# checks if the first occurance of a number is 0 or not, return false if 0 is first
def check_zero_location(s):
    # g is used as a str to check later
    g = ""
    for i in s:
        if i.isnumeric():
            # this adds the string numbers to x
            g += i
            continue
        else:
            continue
    if g.find("0") != 0:
        return True
    else:
        return False

# checks that there is no periods, spaces, or punctuation marks allowed
# checks if there is numbers in the middle
def digit_check(s):
    if s.isalpha():
        return True
    elif s.isdigit():
        if s[2:5].isdigit():
            return True
        else:
            return False
    elif s.isalnum():
        x = len(s) - 1
        for letter in s[:x]:
            if letter.isalpha():
                continue
            elif letter.isnumeric():
                z = s.find(letter) + 1
                if letter.isnumeric() & s[z].isnumeric():
                    continue
                else:
                    return False
        return True
    else:
        return False




if __name__ == "__main__":
    main()
