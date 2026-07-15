# try:
#     print(5/0)
# # except ZeroDivisionError:
# #     print("cannot divide by zero")




# print("give me two numbers to divide:")
# print("Enter ('q) to quit:")

# while True:
#     a = input("Enter first numbers:")
#     if a == 'q':
#         break

#     b = input("Enter second numbers:")
#     try:
#         answer = int(a) / int(b)
#     except ZeroDivisionError:
#         print("Cannot divide by zero")
#     else:
#         print(answer)


print("Give me two numbers to divide:")
print("Enter 'q' to exit:" )

while True:
    a = input("Enter a:")
    if a=='q':
        break
    b = input("Enter b:")

    try:
        answer = int(a)/int(b)
    except ZeroDivisionError:
        print("You cant divide by zero")
    else:
        print(answer)
