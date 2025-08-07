import random

def get_user_choice():
    print("Choose one:")
    print("1. Stone")
    print("2. Paper")
    print("3. Scissors")
    choice = input("Enter 1, 2 or 3: ")
    if choice in ['1', '2', '3']:
        return int(choice)
    else:
        print("Invalid input! Please enter 1, 2, or 3.")
        return get_user_choice()
def get_computer_choice():
    return random.randint(1, 3)
def determine_winner(user, computer):
    choices = {1: "Stone", 2: "Paper", 3: "Scissors"}
    print(f"You chose: {choices[user]}")
    print(f"Computer chose: {choices[computer]}")  
    if user == computer:
        print("It's a tie!")
    elif (user == 1 and computer == 3) or \
         (user == 2 and computer == 1) or \
         (user == 3 and computer == 2):
        print("You win!")
    else:
        print("Computer wins!")
def play_game():
    user_choice = get_user_choice()
    computer_choice = get_computer_choice()
    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")
    result = determine_winner(user_choice, computer_choice)
    print(result)
play_game()
