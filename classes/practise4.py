class users():
    def __init__(self,first_name,last_name,age,login_attempt):
        self.first_name = first_name 
        self.last_name = last_name
        self.age = age
        self.login_attempt = login_attempt

    def describe_user(self):
        print("My Name is :" + self.first_name +" " +  self.last_name)
        print("My age is: " + str(self.age))

    def greet_user(self):
        print("Hello " + self.first_name + " " +self.last_name)

    def  increment_login_attempts(self):
        self.login_attempt += 1

    def reset_login_attempts(self,num):
        self.num = num
        print("After restting login attemp :"+ str(self.num))
        
        

s = users('sharad','tejankar',21,1)
s.describe_user()
s.greet_user()
s.increment_login_attempts()
s.increment_login_attempts()
s.increment_login_attempts()

print("login attempts = ", s.login_attempt)

s.reset_login_attempts(0)

