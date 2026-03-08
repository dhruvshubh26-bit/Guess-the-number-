import random

computer_guess = random.randint(1,100)
name_dict={}

for j in range (1,6):
    name=input("Enter your name : ")
    for i in range (1,51):

        your_guess = int(input("Enter a number : "))
        if(computer_guess==your_guess):
            print(f"You guessed right number {computer_guess}\nTotal Count {i}")
            break
        elif(computer_guess>your_guess):
            print("GO up")
        elif(computer_guess<your_guess):
            print("GO Down")
    name_dict.update({name:i})


print(name_dict)






