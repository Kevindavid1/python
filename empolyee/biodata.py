while True:
    print("press one to add data ,press 2 to exit")
    choice=int(input("enter your choice:"))
    if choice==1:
        name=str(input("enter the name:"))
        age=int(input("enter the age:"))
        dob=str(input("enter the dob:"))
        marks=int(input("enter the marks"))
        print("choice",choice)
        print("name",name)
        print("age",age)
        print("dob",marks)
    elif choice==2:
        print("exit")
        break
    else:
        print("invalid choice")