cost=int(input("enter the cost"))
if cost>200000:
    print("15%tax")
    print("tax amount=",cost*(15/100))
elif 100000<cost<200000:
    print("10%tax")
    print("tax amount=",cost*(10/100))
elif cost<100000:
    print("5%tax")
    print("tax amount=",cost*(5/100))
else:
    print("invalid amount")