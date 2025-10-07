def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div (a,b):
    return a/b
def mod (a,b):
    return a%b


a=float(input("enter a number"))
b=float(input("enter a number"))
c=input("""enter a fun:
for +=add(a,b)
-=sub(a,b)
*=mul(a,b)
/=div(a,b)
%=mod(a,b)""")      
if c=="add(a,b)":
     print(add(a,b))
else:
    if c=="sub(a,b)":
         print(sub(a,b))
    else:
        if c=="mul(a,b)":
             print(mul(a,b))
        else:
            if c=="div(a,b)":
                print(div(a,b))
            else :
                if c=="mod(a,b)":
                    print( mod(a,b))
    
