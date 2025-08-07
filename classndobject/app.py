from data.feature import User
from data.color import Color
from data.pic import AsciiArtPrinter
from data import loading
from data.anime import AsciiAnimator
# # tesing 

# user1=User("Foo","foo@gmail.com","foo@123")
# user2=User("Boo","boo@gmail.com","boo@123")

# print(user1.getName())
# print(user2.getName())
# print(user1.getName())
while True:


    animate=AsciiArtPrinter()
    print(animate.print_random_face())
    print(f"{Color.GREEN}1 to signin , 2 to login , 0 to Exit{Color.RESET}")
    choice=int(input(f"{Color.BLUE}Enter your choice: {Color.RESET}"))
    if choice == 1:
        an=AsciiAnimator()
        print(an.play_one_random())
        print(f"{Color.YELLOW}------Sign page------{Color.RESET}")
        name=str(input(f"{Color.MAGENTA}Enter your name:{Color.RESET}"))
        email=str(input(f"{Color.MAGENTA}Enter your email:{Color.RESET} "))
        password=str(input(f"{Color.MAGENTA}Enter your password:{Color.RESET}"))
        user1=User(name,email,password)
        print(f"{Color.GREEN}---------Signin successfull--------{Color.RESET} ")
        print("\n")
    elif choice == 2:
        animate=AsciiArtPrinter()
        print(animate.print_random_face())
        email=str(input(f"{Color.MAGENTA}Enter your email:{Color.RESET} "))
        password=str(input(f"{Color.MAGENTA}Enter your password:{Color.RESET} "))
        verifyuser=user1.getEmail()
        verifypassword=user1.getPassword()
        if email == verifyuser:
            if password==verifypassword:
                while True:
                    
                    print(f"{Color.YELLOW}-------Dashboard--------{Color.RESET}")
                    print(f"Welcome {user1.getName()}")
                    print(f"{Color.GREEN} 1 to edit user name,2 to edit Password ,3 to edit Email, 4 to view profile, 0 to logout{Color.RESET}")
                    choice1=int(input(f"{Color.BLUE}Enter your choice:{Color.RESET} "))
                    if choice1 ==1:
                        name=str(input("Enter your old user name:"))
                        if name== user1.getName():
                            Newusername=str(input("Enter your New username: "))
                            user1.setName(Newusername)
                            print(f"{Color.GREEN}User name have been updated successfully{Color.RESET}")
                    elif choice1 ==2:
                        password=str(input("Enter your old password:"))
                        if(password == user1.getPassword()):
                            Newpassword=str(input("Enter your New password: "))
                            user1.setPassword(Newpassword)
                            print(f"{Color.GREEN}Password change success{Color.RESET}") 
                    elif choice1 ==3:
                        email=str(input("Enter your old email:"))
                        if(email == user1.getEmail()):
                            Newemail=str(input("Enter your New email: "))
                            user1.setEmail(Newemail)
                            print(f"{Color.GREEN}Email have been changed successfully{Color.RESET}")              

                    elif choice1 == 4:
                        print(f"{Color.YELLOW}-------Profile page--------{Color.RESET}")
                        print(loading.progress_bar1(100))
                        print("Name:",user1.getName())
                        print("Email:",user1.getEmail())
                        print("Password:",user1.getPassword())
                    elif choice1==0:
                        print(loading.progress_bar(100))
                        print(f"{Color.GREEN}Logout successfull{Color.RESET}")
                        break

            else:
                print(f"{Color.RED}Incorrect password{Color.RESET}")
        else:
            print(f"{Color.RED}User not found!!!{Color.RESET}")
    
    elif choice==0:
        print(loading.loading_animation(f"Exit...",duration=1))
        break

    else:
        print(f"{Color.RED}Invaild choice !!!{Color.RESET}")