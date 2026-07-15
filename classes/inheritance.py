# class car():
#     def __init__(self ,make,model,year):
#         self.make = make
#         self.model = model
#         self.year = year  
#         self.average= 20  

#     def get_info(self):
#         long_run = str(self.year) + ' ' + self.model + ' ' + self.make + '.'
#         return long_run.title()
    
# class electric_car(car):
#     def __init__(self,make,model,year):
#         super().__init__(make,model,year)


# m = electric_car('Tata','punch',2024)
# print(m.get_info())



# class car():
#     def __init__(self,make,model,year):
#         self.make = make
#         self.model = model
#         self.year = year

#     def get_info(self):
#         long_run = str(self.year) + ' ' + self.model + ' ' + self.make + '.'
#         return long_run.title()

# class electirccar(car):
#     def __init__(self,make,model,year):
#         super().__init__(make,model,year)
#         self.bettery_size = 100

#     def show_bettery(self):
#         print("The battery capacity is:"  + str(self.bettery_size) + "khw bettery")

# m  = electirccar('tesla','s',2016)
# print(m.get_info())
# m.show_bettery()


