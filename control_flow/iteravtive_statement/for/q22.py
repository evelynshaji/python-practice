#enter temp for 7 days and find the highest temp
high_temp=0
for i in range(1,8):
    temp=int(input("enter the temperature"))
    if temp>high_temp:
        high_temp=temp
print("highest temperature=",high_temp)