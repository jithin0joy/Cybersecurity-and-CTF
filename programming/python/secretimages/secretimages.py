
words = { '.png': 0 , '.bmp': 0 , '.jpeg': 0 }
sol = []

str =input()
images = list(str.split(" "))

for i in range(0,len(images)):
    filetype = images[i]
    for j,k in words.items():
        if filetype.endswith(j):
            words[j] +=1

for j,k in words.items():
    sol.append(k)
    
print(*sol)