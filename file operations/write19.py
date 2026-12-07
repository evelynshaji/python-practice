products = {
    "Rice": 5,
    "Milk": 15,
    "Sugar": 8,
    "Wheat": 20,
    "Oil": 6
}

f = open("inventory.txt", "w")

for i in products:
    f.write(i + ":" + str(products[i]) + '\n')

f.close()

f = open("inventory.txt", "r")

for i in f:
    data = i.rstrip('\n').split(':')
    quantity = int(data[1])

    if quantity < 10:
        print(data[0], quantity)

f.close()