
uppercase=""
lowercase=""
odddigits=""
evendigits=""
S = input()
for char in S:
    if(char.isupper()):
        uppercase += char
    if(char.islower()):
        lowercase += char
    if(char.isnumeric()):
        if(int(char)%2==0):
            evendigits += char
        else:
            odddigits +=char
            
res = ''.join(sorted(lowercase)) + \
      ''.join(sorted(uppercase)) + \
      ''.join(sorted(odddigits)) + \
      ''.join(sorted(evendigits))
print(res)
