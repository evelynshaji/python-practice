#a store recieves stock from 5 products.enter quantity and calculate total stock
total=0
for i in range(1,6):
    quantity=int(input("enter the quantity of product"))
    total+=quantity
print("total stock=",total)
