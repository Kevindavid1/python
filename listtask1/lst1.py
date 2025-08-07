lst=[]
times=int(input("Enter How many num to add a list: "))
for x in range(times):
    num=int(input("enter values:"))
    lst.append(num)
print(lst)
lstset=set(lst)
lst2=list(lstset)
print(lst2)
for x in lst2:
    print(f"{x}:{lst.count(x)}") 
   
