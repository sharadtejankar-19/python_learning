# def name(first_name,last_name):
#     person = {'first':first_name,'last':last_name}
#     return person

# cricketer = name('sharad','tejankar')
# print(cricketer)


def name(first_name,last_name,age=" "):
    person = {'first':first_name,'last':last_name}
    if age:
        person[age] = age

    return person

cricketer = name('sharad','tejankar',age=90)
print(cricketer)