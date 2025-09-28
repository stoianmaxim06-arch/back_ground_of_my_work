import random

numbers = []
for i in range(100):
    numbers.append(random.randint(0,10000))

with open("numbers.txt", "w") as file:
    for num in numbers:
        file.write(str(num) + "\n")
        
