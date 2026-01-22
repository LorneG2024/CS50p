from datetime import date
import sys
import inflect


def main():
    date1 = date.today()
    bday = input("Date of birth: ")
    date2 = collect_birthday(bday)
    timedelta = date1 - date2
    delta_minutes = convert_minutes(timedelta.days)
    print(delta_minutes)

#error handles to make sure isoformat is used, else sys exit :: returns a date object
def collect_birthday(bdate):
    try:
        return date.fromisoformat(bdate)
    except:
        sys.exit("Invalid date")

# takes timedelta object in days, makes it minutes and converts to a string representative of the number
def convert_minutes(x):
    p = inflect.engine()
    try:
        string_eng = p.number_to_words(x * 1440)
        return string_eng.replace(" and "," ").capitalize() + " minutes"
    except:
        sys.exit("Not an int")
if __name__ == "__main__":
    main()
