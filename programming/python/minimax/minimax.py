
str = input()
number = list(str.split(" "))
sumlist = []
for i in range(0,len(number)):
    sum = 0
    for j in range(0,len(number)):
        if i == j:
            continue
        else:
            sum = sum + int(number[j])
    sumlist.append(sum)
print(min(sumlist),max(sumlist))
