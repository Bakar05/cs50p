due_amount = int(50)
coin_added = 0

print("amount due:", abs(due_amount))

while due_amount !=0:
    coin = int(input("insert coin:"))
    
    if coin in (5, 10, 25):
        due_amount-=coin
        coin_added+=coin

    if coin_added >= 50:
        print("Change Owed:", abs(coin_added - 50))
        break
    else:
        print("amount due:", abs(due_amount))

