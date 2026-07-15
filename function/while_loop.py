# def name(first_name,last_name):
#     full_name = first_name +" " + last_name
#     return full_name

# while True:
#     f_name = input("Enter First name:")
#     l_name = input("Enter last name:")

#     print("Full name")

#     cricketer = name(f_name,l_name)
#     print("Hello" + cricketer)


def name(first_name,last_name):
    full_name = first_name +" " + last_name
    return full_name

while True:
    print("Full name")
    print("Enter 'q' to exit at anytime")

    f_name = input("Enter First name:")
    if(f_name == 'q'):
        break

    l_name = input("Enter last name:")
    if(l_name == 'q'):
        break

    

    cricketer = name(f_name,l_name)
    print("Hello" + cricketer)

