import re

email = input("Whats your email?").strip()
#don't parse emails with Regex
if re.search(r"^[a-zA-Z0-9]+@[^@]+\.edu$", email):
    print("Valid")
else:
    print("invalid")

#[a-zA-Z0-9] = \w
# (r"^[a-zA-Z0-9]+@[^@]+\.edu$", email)
# r"^\w+@\w\.edu$", email
# ^ start matching at beginning at the start
# ^ also can negate whats to the right
# + 1 or more repetitions
# . any character except a newline
# * 0 or more repititions
# ? 0 or 1 repetition
# {m} m repetitions
# {m,n} m-n repetitions so m = 1 and n = 3 it would be 1 to 3 repetitions
# $ match at the end just before the newline
# \ match on first char on the right so a "." is \. not the . operation
# for the \ you need to add r"" at the begin to tell raw string, should always use a r"" good practice
# [] set of characters
# [^] complementing the set , means cannot match any of these chars
# \d decimal digit \D not a decimal digit; \s whitespace charc \S not whitspace;
# \w word char as well as numbers and underscores \W not a word charcter
# | means OR
# ( groups things together ) also whats in the () is returned to you
# (?:...) non-capturing version, means to group for the search but don't return the value to me
# addition flags to add to re.search; re.IGNORECASE; re.MULTILINE; re.DOTALL char + newlines;
# re.match start search at start so no ^ needed at the start of the r""
# re.fullmatch does both ^ and $ at the start and end so no need to do r"^asdb$" etc
