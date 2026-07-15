class restaurant():
    def __init__(self,name,c_type):
        self.name = name
        self.c_type = c_type

    def  describe_restaurant(self):
        print("Name of restaurent is " + self.name.title())
        print("The Type of cusine in your resto are:" + self.c_type.title())

    def open_restaurant(self):
        print(self.name.title() + " This restaurent is open")

# t = restaurant('tiranga','non_veg')
# t.describe_restaurant()
# t.open_restaurant()

# print()
# j = restaurant('jiwhala','veg')
# j.describe_restaurant()
# j.open_restaurant()

# print()
# s = restaurant('Sharad','Veg and Non veg')
# s.describe_restaurant()


