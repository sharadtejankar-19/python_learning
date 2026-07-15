# class restaurant():
#     def __init__(self,name,c_type):
#         self.name = name
#         self.c_type = c_type

#     def  describe_restaurant(self):
#         print("Name of restaurent is " + self.name.title())
#         print("The Type of cusine in your resto are:" + self.c_type.title())

#     def open_restaurant(self):
#         print(self.name.title() + " This restaurent is open")

# class IceCreamStand(restaurant):
#     def __init__(self,name,c_type):
#         super().__init__(name,c_type)
#         self.flavors = ['vanilla','chocklate','mango']


#     def display(self):
#         print("The flavors of ice creams are:")
#         for flavor in self.flavors:
#             print(flavor)


# t = IceCreamStand('tirganga','non_veg')
# t.describe_restaurant()
# t.open_restaurant()
# t.display()






# class users():
#     def __init__(self,first_name,last_name,age):
#         self.first_name = first_name 
#         self.last_name = last_name
#         self.age = age

#     def describe_user(self):
#         print("My Name is :" + self.first_name +" " +  self.last_name)
#         print("My age is: " + str(self.age))

#     def greet_user(self):
#         print("Hello " + self.first_name + " " +self.last_name)

# class Admin(users):
#     def __init__(self,first_name,last_name,age):
#         super().__init__(first_name,last_name,age)
#         self.privileges = [ "can add post", "can delete post", "can ban user"]

#     def show_privileges(self):
#         print("The list of priveilleges admin have:")
#         for pri in self.privileges:
#             print(pri)

# a = Admin('sharad','Tejankar',21)
# a.show_privileges()
# a.describe_user()
# a.greet_user()

    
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

class  Privileges():
    def __init__(self):
        self.privileges = [ "can add post", "can delete post", "can ban user"]

    def show_privileges(self):
        print("The privileged of admin are")
        for pri in self.privileges:
            print(pri)

class Admin(users):
    def __init__(self,first_name,last_name,age):
        super().__init__(first_name,last_name,age)
        self.privileges = Privileges()

a = Admin("Sharad","Tejankar",21)
a.describe_user()
a.greet_user()
a.privileges.show_privileges()
