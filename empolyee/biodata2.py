i=0
times=int(input("how many times:"))
for i in range(times):
   Name=str(input("Enter your name:"))
   Age=int(input("Enter your age:"))
   DateOfBirth=str(input("Enter your Date of Birth:"))
   Salary=int(input("Enter your salary:"))
   Quaterannumsalary=Salary*3
   Halfannumsalary=Salary*6
   Annumsalary=Salary*12
   print("Name:",Name)
   print("Age:",Age)
   print("DateOfBirth:",DateOfBirth)
   print("salary of perquaterannum:",Quaterannumsalary,"salary of perhalfannum",Halfannumsalary,"salary of perannum",Annumsalary)
   print("one employee added")