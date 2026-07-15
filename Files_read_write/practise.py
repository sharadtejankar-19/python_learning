# filename = 'larning.txt'

# with open(filename) as file_object:
#     contents = file_object.read()
#     print(contents)


# filename = 'larning.txt'

# with open(filename) as file_object:
#     lines = file_object.readlines()

# line_st = " "
# for line in lines:
#     print(line)


# filename = 'larning.txt'
# with open(filename) as file_object:
#     lines = file_object.readlines()

# for line in lines:
#     print(line.replace("python","C").strip())



while True:

    reason = input("Enter reason for why they like programming (or 'quit to exit:):")
    if reason.lower() == "quit":
        break

    with open("guest.txt" , "a") as file:
        file.write(reason)

print("Your name has been saved to guest.txt..")