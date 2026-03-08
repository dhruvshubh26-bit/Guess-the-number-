import random

computer_guess = random.randint(1,100)

for i in range (1,50):
    your_guess = int(input("Enter a number : "))
    if(computer_guess==your_guess):
        print(f"You guessed right number {computer_guess}")
        break
    elif(computer_guess>your_guess):
        print("GO up")
    elif(computer_guess<your_guess):
        print("GO Down")


