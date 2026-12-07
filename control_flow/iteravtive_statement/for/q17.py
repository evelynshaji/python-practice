#a customer buys 4 items.enter the price of each item and find the total bill
total=0
for i in range(1,5):
    price=int(input("enter the price "))
    total+=price
print("total amount=",total)