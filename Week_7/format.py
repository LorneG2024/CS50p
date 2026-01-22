import re
import sys

name = input("What's your name? ").strip()

matches = re.search(r"^(.+), (.+)$", name)
if matches:
    #last = matches.group(1)
    #first = matches.group(2)
    # last, first = matches.groups()
    name = matches.group(2) + " " + matches.group(1)

print(f"hello, {name}")
