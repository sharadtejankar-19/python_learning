class users():
    def __init__(self,first_name,last_name,age):
        self.first_name = first_name 
        self.last_name = last_name
        self.age = age

    def describe_user(self):
        print("My Name is :" + self.first_name +" " +  self.last_name)
        print("My age is: " + str(self.age))

    def greet_user(self):
        print("Hello " + self.first_name + " " +self.last_name)

s = users('sharad','tejankar',21)
s.describe_user()
s.greet_user()


h = users('harsh','tejankar',12)
h.describe_user()
h.greet_user()