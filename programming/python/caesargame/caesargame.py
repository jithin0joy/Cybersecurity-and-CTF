def encrypt():
    cipher = " "
    pos = 0
    j = 0
    for i in range(0,len(word)):
        low = word[i].lower()
        if ord(low) >= 97 and ord(low) < 123:
            pos = ord(low)
            for j in range(0,shift):
                pos = pos + 1
                if pos > 122:
                    pos = 97
            if word[i].isupper():
                word[i]=chr(pos).upper()
            else:
                word[i]=chr(pos)
    cipher = ''.join(word)   
    print(cipher) 


def decrypt():
    cipher = " "
    pos = 0
    j = 0
    for i in range(0,len(word)):
        low = word[i].lower()
        if ord(low) >= 97 and ord(low) < 123:
            pos = ord(low)
            for j in range(0,shift):
                pos = pos - 1
                if pos < 97:
                    pos = 122
            if word[i].isupper():
                word[i]=chr(pos).upper()
            else:
                word[i]=chr(pos)
    cipher = ''.join(word)   
    print(cipher) 


shift = int(input())
cryptokey = int(input())
str = input()
word = list(str)
if cryptokey == 0:
  encrypt()
else:
    decrypt()
