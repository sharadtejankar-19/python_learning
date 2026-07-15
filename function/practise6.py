import random

print("Snake-Water_Gun")

computer = random.choice([1,0,-1])
yourstr = int(input("Enter your choise:"))
youDict = {'s':1,'w':1,'g':0}
reverseDict = {1:'snake',-1:'water',0:'gun'}

you = youDict[yourstr]

print(f"You choise {reverseDict[you]}\nComputer choice {reverseDict[computer]}")

if(computer==you):
    print("Draw")
else:
    if(computer == -1 and you == 1):
        print("You win")

    elif(computer == -1 and you == 0):
        print("You Lose!!!")

    elif(computer==1 and you == -1):
        print("You lose !!!")

    elif(computer == 1 and you == 0):
        print("You win")

    elif(computer == 0 and you == 1):
        print("You Lose!!!")

    elif(computer == 0 and you == -1):
        print("You win")