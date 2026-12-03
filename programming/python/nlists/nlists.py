def markorder():
    #sorting marks in seperate list
    if(limit<2):
        return
    if((limit ==2) and (studentlist[0][1] == studentlist[1][1])):
        return
    dup_items = set()
    for i in range(limit):
        if(studentlist[i][1] not in dup_items):
            marklist.append(float(studentlist[i][1]))
            dup_items.add(studentlist[i][1])
    print(dup_items)
    print(marklist)
    marklist.sort()
    #adding students with second smallest marks in ans
    for i in range(limit):
        if (float(studentlist[i][1]) == marklist[1]):
            ans.append(studentlist[i][0])

limit = int(input())
studentlist = []
templist = []
marklist = []
ans = []

#input nested list
for i in range(limit):
    for i in range(0,2):
        templist.append(input())
    studentlist.append(templist)
    templist = []
#calling function
markorder()
#sorting students
ans.sort()
for i in range(0,len(ans)):
    print(ans[i])
