
numbers=input()
listofNumbers=list(numbers.split(" "))
for i in range(0, len(listofNumbers)): 
    listofNumbers[i] = int(listofNumbers[i])
print(listofNumbers)
