#function to check local part
def local():
    n = len(localpart)
    if localpart[0] == '.' or (localpart[n-1] == '.' ) and n < 64:
        return False
    anslist = list(set(localpart)-set(lowercaselist))
    anslist = list(set(anslist)-set(uppercaselist))
    anslist = list(set(anslist)-set(numberlist))
    anslist = list(set(anslist)-set(speciallist))
    if not anslist:
        return True
    else:
        return False

#function to check domain part
def domain():
    n = len(domainpart)
    for i in range(1,n-2):
        if domainpart[i] == '-':
            return False
    anslist = list(set(domainpart)-set(numberlist))
    if not anslist:
        return False
    anslist = list(set(anslist)-set(lowercaselist))
    anslist = list(set(anslist)-set(uppercaselist))
    anslist = list(set(anslist)-set(speciallist2))
    if not anslist:
        return True
    else:
        return False

#function to check extension part
def extension():
    n = len(extensionpart)
    if n > 3:
        return False
    anslist = list(set(extensionpart)-set(lowercaselist))
    anslist = list(set(anslist)-set(uppercaselist))
    anslist = list(set(anslist)-set(numberlist))
    if not anslist:
        return True
    else:
        return False

#initialize all variables
lowercaselist = []
uppercaselist = []
numberlist = ['0','1','2','3','4','5','6','7','8','9']
speciallist = ['!','#','$','%','^','&','*','{','}','|','~','_','+','-','=','/',"'",'.']
speciallist2 = ['-']
flag1,flag2,flag3 = True,True,True

for i in range(97,123):
    lowercaselist.append(chr(i))

for i in range(65,91):
    uppercaselist.append(chr(i))

#Formatting input
str = input()
email = str.split("@")
str = email[1]
email[1:] = str.split(".")

localpart = list(email[0])
domainpart = list(email[1])
extensionpart = list(email[2])

#checking all 3 parts
flag1 = local()
flag2 = domain()
flag3 = extension()
if(flag1 == flag2 == flag3):
    print("True")
else:
    print("False")