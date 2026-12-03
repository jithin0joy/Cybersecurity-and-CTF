
def istriangle():
        count = 0
        for i in range(0,len(lengthofChops)):
                if(int(a) + int(b) > lengthofChops[i] \
                and int(a) + lengthofChops[i] > int(b) \
                and lengthofChops[i] + int(b) > int(a) ):
                        count+=1
        return count



a,b,r = input().split()
numberofChopsticks = int(input())
lengthofChops = input().split(" ")
lengthofChops = list(map(int,lengthofChops))
possible = istriangle()
if(possible >= int(r)):
        print(possible)
        print("Natsu")
else:
        print(possible)
        print("Grey")

