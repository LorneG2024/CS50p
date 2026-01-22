#print the initial cost of the coke

# have to have a while loop that checks if the coins are 50,25,10,5 nothing else
# and if the coin value is good than do math and output the new amount due
# ask the user for the coins they insert, repeat until cost is 0 or less than and
# if change is due
cost = int(50)
while cost >= 0:
    print("Amount Due:", cost)
    payment = int(input("Insert Coin: "))
    if payment < cost:
        match payment:
            case 25 | 10 | 5:
                cost = cost - payment
            case _:
                continue
    elif payment == cost:
        cost = cost - payment
        print("Change Owed:", cost)
        break
    else:
        cost = (payment - cost)
        print("Change Owed:", cost)
        break
    continue


