n,m = input().split()
student = []
studentstoremove = []
rank = {}
ranklist = {}
fail = []
total = 0
j = 1

# inputting name and marks
s1 = []
for i in range(0,int(n)):
   s1.append(0)
for i in range(0,int(m)):
    templist = []
    name = input()
    student.append(name)
    str = input()
    marks = str.split(" ")
    marks = list(map(int, marks))
    student.append(marks)
  
#putting failed students to 0
for i in range(0,len(student),2):
    for j in range(0,len(student[i+1])):
        if(student[i+1] != 0):
            if  student[i+1][j] < 40 :
                student[i+1] = 0

# caluculating averages
for i in range(0,len(student),2):
    total =0
    if(student[i+1] != 0):
        for j in range(0,len(student[i+1])):
            if student[i+1] != 0:
                total = total + student[i+1][j]
    avg = total / int(n)
    student[i+1] = avg

#finding positions to delete
for i in range(0,len(student),2):
    if(student[i+1] == 0):
        fail.append(student[i])
        studentstoremove.append(i)

#deleting failed students
k = 0
for i in range(0,len(studentstoremove)):
    del student[studentstoremove[i] - k:(studentstoremove[i]+2) - k]
    k = k + 2
      
#converting to dictionary
for i in range(0,len(student),2):
    rank[student[i]] = student[i+1]

#sorting the dictionary
rank = dict(sorted(rank.items(), key=lambda x : x[1],reverse = True))

#ranking the students
j = 1
for v,k in rank.items():
    ranklist[j] = v
    j = j + 1

#printing final result
print(ranklist)
if fail:
    print(sorted(fail))