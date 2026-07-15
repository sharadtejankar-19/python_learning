# fruits = ['apple','banana','grapes']
# for fruit in fruits:
#     print("I like " + " " + fruit)

# print("This is all about me")


# fruits = ['apple','banana','grapes']
# for fruit in fruits:
#     if(fruit == 'apple'):
#         print("i dont like apple")
#     else:
#         print("I like " + " " + fruit)
# print("This is all about me")


total_fruits = ['apple','banana','grapes','pineapple','guava','watermelon']
available_fruits = ['watermelon','grapes','banana']

for fruit in available_fruits:
    if fruit in total_fruits:
        print("I like " + " " + fruit)
    else:
        print("Not available" + " " + fruit)