
t = 1
n1,n2,n3 = 0,0,1
divisions = int(input())
while t != 0:
    sum = n1+n2+n3
    n1 = n2
    n2 = n3
    n3 = sum
    x = len([i for i in range(1,sum+1) if not sum % i])
    if divisions == 0:
        print(0)
        t = 0
    if x >= divisions:
        print(sum)
        t = 0