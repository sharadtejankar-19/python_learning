filename = 'programming.txt'

with open(filename,'w') as file_object:
    file_object.write("I Love programming...")
    file_object.write("I love creating games")


# filename = 'programming.txt'

# with open(filename,'w') as file_object:
#     file_object.write("I Love programming...\n")
#     file_object.write("I love creating games\n")


# filename = 'programming.txt'

# with open(filename,'a') as file_object:
#     file_object.write("I Love criket...\n")
#     file_object.write("I love batting...\n")


# filename = 'programming.txt'

# while True:
#     name = input("Enter name (or quit to exit) :")
#     if name.lower() == "quit":
#         break
#     print(f"Hello , {name} ..")

#     with open(filename,"a") as file:
#         file.write(name + "\n")


# filename = 'programming.txt'

# while True:
#     reason = input("Enter reason for why they like programming (or quit to exit) :")
#     if reason.lower() == "quit":
#         break

#     with open(filename,"a") as file:
#         file.write(reason + "\n")