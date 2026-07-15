from random import randint


class dies():
    def __init__(self,sides=6):
        self.sides = sides

    def roll_die(self):
        x = randint(1,self.sides)
        print("The random numbers (1-6):" , x )

print("6 side dies:")
die6 = dies()
for i in range(10):
    die6.roll_die()

print("10 side dies:")
die10 = dies(10)
for i in range(10):
    die10.roll_die()

print("20 side dies:")
die20 = dies(20)
for i in range(20):
    die10.roll_die()