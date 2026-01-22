
def main():
    user_input = input("camelCase: ").strip()
    x = convert_camel(user_input)
    print ("snake_case: " + x)

def convert_camel(text):
    b = ""
    for capital_letter in text:
        if capital_letter.isupper():
            a = "_" + capital_letter.lower()
            b = b + a
        else:
            b = b + capital_letter
    return b


if __name__ == "__main__":
    main()
