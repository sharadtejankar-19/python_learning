# def cricket(*topping):
#     print(topping)

# cricket('virat')
# cricket('rohit','sharad')


# def cricketer(*players):
#     print("Making a circket team with following players")
#     for play in players:
#         print(" " + play)

# cricketer('Virat')
# cricketer('Rohit','Laxman','Shreyass','Gill')



# def cricketer(size,*players):
#     print("making a cricket team with following players with jersy no :",str(size))
#     for play in players:
#         print(players)

# cricketer(18,'virat')
# cricketer(45,'rohit',77,'gill')






# def profile(first,last,**info):
#     infom = {}
#     infom['first_name'] = first
#     infom['last_name'] = last

#     for key,value in info.items ():
#         infom[key] = value
#     return infom

# user_info = profile('sharad','tejankar',location='wadgaon tejan',filed='physics')
# print(user_info)



# def cars(manu,model,**info):
#     infom = {}
#     infom['manufacturere'] = manu
#     infom['model_name']= model

#     for key,value in info.items():
#         infom[key] = value
#     return infom

# user_info = cars('tata','indigo',color='black',capacity='18')
# print(user_info)

