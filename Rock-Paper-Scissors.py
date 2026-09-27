import random
import time

running=True
while running:
    run=True
    while run:
        print("-------------------")
        user_choice=input("Enter ur choise(Rock,Paper,Scissors): " ).lower()
        if user_choice=="rock" or user_choice=="paper" or user_choice=="scissors":
            run=False
        else:
            print("select from Rock,Paper,Scissors Please")
    bot_choice = random.choice(["rock","paper","scissors"])
    if user_choice=="rock" and bot_choice == "scissors":
        time.sleep(2)
        print("YOU WIN!")
    elif user_choice=="paper" and bot_choice == "rock":
        time.sleep(2)
        print("YOU WIN!")
    elif user_choice=="scissors" and bot_choice == "paper":
        time.sleep(2)
        print("YOU WIN!")
    elif user_choice==bot_choice:
        time.sleep(2)
        print("Draw")
    else:
        time.sleep(2)
        print("You loose")
    print(f"Your Choice: {user_choice}, Bot choice: {bot_choice}")
    print("-------------------")
    Play=input("Do u want to play more(y,n): ").lower()
    if Play=='n':
        running=False 