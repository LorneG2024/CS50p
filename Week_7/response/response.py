import validators

email_address = input("What's your email address? ")
if is_valid := validators.email(email_address):
    print("Valid")
else:
    print("Invalid")
