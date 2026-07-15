# class car():
#     def __init__(self ,make,model,year):
#         self.make = make
#         self.model = model
#         self.year = year

#     def get_info(self):
#         long_run = str(self.year) + ' ' + self.model + ' ' + self.make + '.'
#         return long_run.title()
    

# m = car('Tata','punch',2024)
# print(m.get_info())

# print(m)



# class car():
#     def __init__(self ,make,model,year):
#         self.make = make
#         self.model = model
#         self.year = year  
#         self.average= 20  //default value for attibutes

#     def get_info(self):
#         long_run = str(self.year) + ' ' + self.model + ' ' + self.make + '.'
#         return long_run.title()
    
#     def show_average(self):
#         print("The car average is :" + str(self.average))
    

# m = car('Tata','punch',2024)
# print(m.get_info())

# m.show_average()




class car():
    def __init__(self ,make,model,year):
        self.make = make
        self.model = model
        self.year = year  
        self.average= 20  

    def get_info(self):
        long_run = str(self.year) + ' ' + self.model + ' ' + self.make + '.'
        return long_run.title()
    
    def show_average(self):
        print("The car average is :" + str(self.average))

    def increment_average(self,ave):
        self.average += ave

    

m = car('Tata','punch',2024)
print(m.get_info())

# m.average = 200
# m.show_average()

m.increment_average(21)
m.show_average()

