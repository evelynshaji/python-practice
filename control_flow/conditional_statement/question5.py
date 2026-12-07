#enter num..find last didgit..check if its divisible by 3


n=int(input("enter a  number"))
last_digit=n%10
if last_digit%3==0:
    print("it is divisible by 3")
else:
    print("its not divisible by 3")
