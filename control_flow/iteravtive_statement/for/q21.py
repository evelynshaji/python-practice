#allow a user only 3 attempts to enter the correct password
password="123456"
for i in range(1,4):
    passd=input("enter the password")
    if passd==password:
        print("correct password")
        break
    else:
        print("incorrect password,try again")
