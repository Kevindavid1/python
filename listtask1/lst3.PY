mylist=[2,4,6,8,10]
def multiply(mylist):

    alternateevens=mylist[::2]
    
    for num in alternateevens:
        num *= mylist
    


result = multiply(mylist)
print("Product of alternate even numbers:", result)

