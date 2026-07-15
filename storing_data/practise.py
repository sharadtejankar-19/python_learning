import json
numbers = [1,2,3,4,5,6]

filename = 'numbers.json'
with open(filename,'w') as file:
    json.dump(numbers,file)