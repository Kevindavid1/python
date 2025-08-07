a=int(input("enter value for a:"))
b=int(input("enter value for b:"))
add=lambda a,b: a+b
print(add(a,b))
sub=lambda a,b: a-b
print(sub(a,b))
multi=lambda a,b: a*b
print(multi(a,b))
divide=lambda a,b: a/b
print(divide(a,b))
all=lambda a,b: a/b+a**2-b*a
print(all(a,b))