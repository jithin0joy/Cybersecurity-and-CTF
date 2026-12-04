str = input()
nmlist = str.split(" ")
athletelist = [] 
for i in range(0,int(nmlist[0])):
        str = input()
        athlete = (str.split(" "))
        athletelist.append(athlete)
        
            
k = input()
if( (int(k)>=0) and (int(k)<int(nmlist[1]))):
    athletelist.sort(key = lambda x: int(x[int(k)]))
    for i in range(0,int(nmlist[0])):
            athletelist[i] = list(map(int, athletelist[i]))
    for i in range(0,int(nmlist[0])):
        print(*athletelist[i])    
