class Car():
    def __init__(self,make,model,year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def  get_descriptive_name(self):
        name = str(self.year) + ' ' + self.model + ' ' + self.make
        return name.title()
    
    def read_odometer(self):
        print("The car has " + str(self.odometer_reading) + " miles on it.")

    def update_odometer(self,milege):
        if milege >= self.odometer_reading:
            self.odometer_reading = milege
        else:
            print("You can't roll into odometer ... ")

    def increment_odometer(self,miles):
        self.odometer_reading += miles

class Bettery():
    def __init__(self,bettery_size = 60):
        self.bettery_size = bettery_size

    def show(self):
        print("The bettery size is " + str(self.bettery_size) + " KWh")

class Electric_Car(Car):
    def __init__(self,make,model,year):
        super().__init__(make,model,year)
        self.bettery = Bettery()

# c = Electric_Car('TATA','Punch',2024)
# print(c.get_descriptive_name())

# c.update_odometer(150)
# c.increment_odometer(200)
# c.read_odometer()

# b = Bettery()
# b.show()

