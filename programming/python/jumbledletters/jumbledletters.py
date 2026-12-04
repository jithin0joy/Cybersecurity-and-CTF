
j = 0
str = input()
str = str.replace(" ","")

word = list(str)
evenword = []

for i in range(0,len(word)):
    if i % 2 != 0:
        evenword.append(word[i])
        word[i] = " "

reverseword = evenword[::-1]

for i in range(0,len(word)):
    if word[i] == " ":
        word[i]=reverseword[j]
        j = j + 1

str = ""
for i in word:
    str += i

print(str)