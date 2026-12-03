x = 0
str = input()
words = list(str.split(" "))
word1 = list(words[0])
word2 = list(words[1])
for i in word1:
        x = x + ord(i) 
        sum1 = x
x = 0
for i in word2:
        x = x + ord(i) 
        sum2 = x
if sum1 == sum2:
    print("True")
else:
    print("False")
    