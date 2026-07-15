import random
x = random.randint(1,100)
a = -1
guesses = 1

while(a!=x):
    a = int(input("Enter number:"))

    if(a>x):
        print("lower number please...")
        guesses+=1
    elif(a<x):
        print("Higer number please..")
        guesses +=1

print(f"You have gussed the correct number {x} in {guesses} attempt")

        