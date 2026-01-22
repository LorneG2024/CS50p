#Validate that a input str is a IPv4 address x.x.x.x where each x is 0-255
import sys

def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    items = []
    items = ip.split(".")
    if len(items) == 4:
        for _ in items:
            if _.isnumeric():
                if len(_) == 1 :
                    _ = int(_)
                    if 0 <= _ <= 255:
                        continue
                    else:
                        return False
                elif len(_) > 1 and _[0] != "0":
                    _ = int(_)
                    if 0 <= _ <= 255:
                        continue
                    else:
                        return False
                else:
                    return False
            else:
                return False
        return True
    else:
        return False


if __name__ == "__main__":
    main()
