class restaurant():
    def __init__(self,name,c_type):
        self.name = name
        self.c_type = c_type
        self.number_served = 0

    def  describe_restaurant(self):
        print("Name of restaurent is " + self.name.title())
        print("The Type of cusine in your resto are:" + self.c_type.title())

    def open_restaurant(self):
        print(self.name.title() + " This restaurent is open")

    def set_number_surved(self,n):
        self.served  = n

    
t = restaurant('tiranga','non_veg')
t.describe_restaurant()
t.open_restaurant()

print("number served :",t.number_served)

t.number_served = 50
print("Number served after change:",t.number_served)

t.set_number_surved(100)
print("The of Customer surved are:" ,t.number_served)







