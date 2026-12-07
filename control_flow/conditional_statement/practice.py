n=int(input("enter number"))
square=n*n
s=str(square)
l=len(str(n))
s_l=len(str(square))
diff=s_l-l
remaining=s[diff:]
i=int(remaining)
if i==n:
    print("yes")
else:
    print("no")