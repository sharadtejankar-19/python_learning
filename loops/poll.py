responses = { }

polling_active = True

while polling_active:
    name = input("Enter your name:")
    response = input("Enter a city you want to visit:")

    responses[name] = response

    repet = input("would you like another person poll? (yes / no):")
    if(repet=='no'):
        polling_active = False

print("Polling Result:")
for name,response in responses.items():
    print(name + " " +  "would you like to visit" +" " +  response + " ")