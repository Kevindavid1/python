username="kevin"
password="1a2s"
username1=str(input("enter a username:"))
password1=str(input("enter a password:"))
if(username==username1 and password==password1):
    print("login")
elif(username==username1 and password!=password1):
    print("invalid password") 
elif(username!=username1 and password==password1):
    print("user name not found")
else:
    print("cant login")
    
