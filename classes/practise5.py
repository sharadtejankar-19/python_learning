# class programmer():
#     company = "Microsoft"

#     def __init__(self,name,salary,emp_id):
#         self.name = name
#         self.salary = salary
#         self.emp_id = emp_id

#     def show(self):
#         print("Company ", self.company)
#         print("The Emp name is :",self.name)
#         print("The Emp salary is :",self.salary)
#         print("The Emp emp id is :",self.emp_id)

    
# name = input("Enter name :")
# salary = int(input("Enter salary:"))
# emp_id = int(input("Enter employee id:"))

# p = programmer(name,salary,emp_id)
# p.show()




# class calculator():
#     def __init__(self,n):
#         self.n = n

#     def square(self):
#         s = self.n * self.n
#         print("The square of n is : ",s)

#     def cube(self):
#         print("The cube of n is:" ,self.n**3)

#     def square_root(self):
#         print("The square root of n is:",self.n**0.5)

#     @staticmethod
#     def greet():
#         print("Hello Sharad")

# n= int(input("Enter n:"))

# c = calculator(n)
# c.greet()
# c.square()
# c.cube()
# c.square_root()



# class attr():
#     def __init__(self,a):
#         self.a = a

#     def show(self):
#         print("The value of a is:",self.a)

# c = attr(a=0)
# c.show()


# import random

# class train():
#     def __init__(self,train_no):
#         self.train_no = train_no

#     def book(self,fro,to):
#         print(f"Ticket is book in train no {self.train_no} from {fro} to {to}")

#     def get_status(self):
#         print(f"The train is running on {self.train_no}:")

#     def fare(self,fro,to):
#         print(f"The ticket fare in train no {self.train_no} from {fro} to {to} is {random.randint(200,6000)}")

# t = train(12000)
# t.book("Shegaon","Pune")
# t.get_status()
# t.fare("Shegaon","Pune")




        