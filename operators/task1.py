def add(num1,num2):
    result=num1+num2
    print("result:",result)
def sub(num1,num2):
    result=num1+num2
    print("result",result)
def multi(num1,num2):
    result=num1*num2
    print("result",result)
def divide(num1,num2):
    result=num1/num2
    print("result",result)           
while True:
    choice=int(input("enter ur choice:"))
    print("1 to add.../n","2 to sub../n","3 to multiply.../n","4 to divide.../n")
    num1=int(input("enter num1:"))
    num2=int(input("enter num2:"))
    if choice==1:
        print("the result is:",num1+num2)
 
    elif(choice==2):
        print("the result is:",num1-num2)
    elif(choice==3):
        print("the result is:",num1*num2)
    elif(choice==4):
        print("the result is:",num1/num2)
    elif(choice==5):
        print("exit")
        break

    else:
        print("invalid choice")


