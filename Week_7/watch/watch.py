import re


def main():
    print(parse(input("HTML: ")))


def parse(s):
    if "youtube" in s:
        matches = re.search(r"(/\w+\")", s)
        if matches:
            a = matches.group(1).strip('"')
            return "https://youtu.be" + a
        else:
            return None
    else:
        return None

if __name__ == "__main__":
    main()
