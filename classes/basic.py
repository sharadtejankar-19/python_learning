class dog():
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def sit(self):
        print(self.name.title() + " is sitting now")

    def eat(self):
        print(self.name.title() + " is eatting now")

m = dog('Willie',20)
s = dog('lucky',21)

print("My dog name is " + m.name.title())
print("My dog is " + str(m.age) + " year old" )


print("My dog name is " + s.name.title())
print("My dog is " + str(s.age) + " year old" )

m.sit()
m.eat()

s.sit()
s.eat()