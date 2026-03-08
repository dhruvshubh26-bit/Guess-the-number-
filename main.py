import random

computer_guess = random.randint(1,1000)

name_dict={}
rev_dict={}
list_of_count=[]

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
    rev_dict.update({i:name})
    list_of_count.append(i)

print(name_dict)
list_of_count.sort()
smallest=list_of_count[0]
winner=rev_dict[smallest]

print(f"The Winner is {winner} \n with the count of {smallest}")






