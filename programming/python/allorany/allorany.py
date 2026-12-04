def palindrome():
    rev = 0
    for i in range(0,len(listofNumbers)):
        temp = int(listofNumbers[i])
        while(temp>0):
            digit = temp%10
            rev = (rev * 10) + digit
            temp = temp // 10
        if (int(listofNumbers[i]) == rev):
            return True
        rev = 0
    return False



integers = input()
listofNumbers = []
flag = 0

listofNumbers = list(integers.split(" "))
for i in range(0,len(listofNumbers)):
    if (int(listofNumbers[i]) <= 0):
        flag = 1
        break
if (flag == 0):
    if(palindrome() == True):
        print(True)
    else:
        print(False)
else:        
    print(False)
    


    
        

            
