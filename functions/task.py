print("student profile")
def info(**student):
    for key,value in student.items():

        print(f"{key}:{value}")
info(name="kevin",age="17",grade="2",score="\ntamil=90",math="90",sci="85",soc="97",eng="98",remarks="\nattendence=90%",behaviour="good",improvemrnt="need to improve in science")

     