import random
def play_game():
    print("welcome to rock-paper-scissors game")
    choice = ["rock" , "paper", "scissores"]

    while True:
        user = input("enter rock , paper, scissors").lower()
        if user in choice:
            break
        print("invalid input")

    computer = random.choice(choice)
    print(f"computer choose {computer}")

    if user == computer:
        print("its draw")
    elif (user == "rock" and computer == "scissors") or \
    (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print(" You win!")
    else:
        print(" Computer wins!")

while True:
    play_game()

    again = input("Do you wanna play again? (yes/no): ")
    if again.lower() != "yes":
        print(" Thanks for playing!")
        break
        
    