# filename = 'alice.txt'

# with open(filename) as file:
#     content = file.read()
#     print(content)


# filename = 'alice.py'

# try:
#     with open(filename) as file:
#         content = file.read()
#         # print(content)
# except FileNotFoundError:
#     msg = "Sorry the file " + filename + " Not found"
#     print(msg)



filename = 'alice.txt'

try:
    with open(filename,encoding="utf-8",errors="ignore") as file_object:
        content = file_object.read()
        # print(content)
except FileNotFoundError:
    msg = "Sorry the file " + filename + " Not found"
    print(msg)

else:
    words = content.split()
    numwords = len(words)
    print("The file " + filename + " has about " + str(numwords) + " words.")


