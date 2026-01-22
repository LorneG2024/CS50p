import sys
import requests
import json
# This is to catch is the user put # of bitcoin in and that the second argument is a number and not a letter.
if len(sys.argv) < 2:
    sys.exit("Missing command-line argument")
elif not sys.argv[1].isalpha():
    # if they gave a number request bitcoin usd value and print it as formatted
    try:
        req = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
        #print(json.dumps(req.json(), indent=4))
        o = req.json()
        t = float(o["bpi"]["USD"]["rate"].replace(",","")) * float(sys.argv[1])
        print(f"${t:,.4f}")
    except requests.RequestException:
        print("Error")

else:
    sys.exit("Command-line argument is not a number")
