x=int(input("enter x:"))
if x==1:
    def even(num):
        num=int(input("num:"))
        for i in range(num+1):
            if i%2==0:    
              print(f"{i} number is even")
    even("num")
elif x==2:
    def odd(num):
        num=int(input("num:"))
        for i in range(num+1):
            if i%2!=0:    
                print(f"{i} number is odd")
    odd("num")