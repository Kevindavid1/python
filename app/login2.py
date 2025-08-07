from data2 import data

email=str(input("enter your email:"))
password=str(input("enter your password:"))
verifyemail=data.data["email"]
verifypassword=data.data["password"]
if email==verifyemail:
    if password==verifypassword:
        print("welcome",data.data["name"])
    else:
        print("incorrect password")
else:
    print("user not found")
