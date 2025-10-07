n=int(input("e"))
i=2
p=0
if n>1:
    for i in range(2,n):
        if n%i==0:
            p=1
            break
    if p==0:
        print("prime")
    else:
        print("com")
else :
    print("neither prime  nor com")


num=int(input("no"))
c=1
n=2
while(n<=num):
    for i in range(2,n):
        if n%2!=0:
            c=c+1
            n=n+1
            print(n)
        

        
