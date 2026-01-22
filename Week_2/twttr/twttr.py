# this problem is similar to camelCase problem, but instead of checking for Capitals
# we are checking for vowels
#maybe use match and a case for the vowels, and if not case to the else
def main():
    user_input = input("Input: ").strip()
    x = shorten_words(user_input)
    print ("Output: " + x)

# check each letter in user input and if it matches a vowel, to not include it in
# the string b
def shorten_words(text):
    b = ""
    for letter in text:
        match letter:
            case "a" | "A" | "E" | "e" | "I" | "i" | "O" | "o" | "U" | "u":
                continue
            case _:
                b = b + letter
    return b


if __name__ == "__main__":
    main()
