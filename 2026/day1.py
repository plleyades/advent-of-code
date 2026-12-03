#read input

with open ("input.txt", "r") as file:
    data = file.read()

ids = [int(line) for line in data.splitlines()] 

#counting 
frequancies = {}

for id in ids:
    if id in frequancies:
        frequancies[id] += 1
    else:
        frequancies[id] = 1

#finding 3 most common ids
top_three = sorted(
    frequancies, key=frequancies.get, reverse=True 
)[:3]

result =1 
for number in top_three:
    result *= number

print(result)

