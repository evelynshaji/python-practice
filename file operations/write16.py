products = {
    "Laptop": 55000,
    "Mobile": 25000,
    "Headphones": 3000,
    "Tablet": 35000
}
f=open("products.txt", "w")
for i in products:
    f.write(i+':'+str(products[i])+'\n')
exp=0
f=open("products.txt", "r")
for i in f:
    data=i.rstrip('\n').split(':')
    price=int(data[1])
    if price>exp:
        exp=price
print(exp)