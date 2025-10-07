a=input("enter the password:")
cn=0
spc=0
cl=0
cu=0
for i in a:
    if i.isalnum():
        if i.isalpha:
            if i.islower():
                cl=cl+1
            else:
                cu=cu+1
        else:
            cn=cn+1
    else:
        spc=spc+1


if (len(a)>=8):
    if(cl>=1)and(cu>=1)and(cn>=1) and(spc>=1):
        print("the password strength is good")
    else :
        print("password not valid")
else:
    print("password strength is week")
