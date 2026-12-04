numbers=input()
total = 1
listofNumbers=list(numbers.split(" "))
for i in range(0, len(listofNumbers)): 
    total = total * int(listofNumbers[i])
print(total)
