from car import Car

my_new_car = Car('Audi','a4',2025)
print(my_new_car.get_descriptive_name())

my_new_car.odometer_reading = 21
my_new_car.read_odometer()