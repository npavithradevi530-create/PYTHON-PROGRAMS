word="Hello world"
print(word.title())

print(word*2)

a=2
d=3
t=1
at=0
li=[]
for i in range(10):
    at=a+(t-1)*d
    t=t+1
    print (at)
    li.append(at)
c=0    
for j in range(0,len(li)):
    c=c+li[j]

print (c)



a=2
r=3
d=10
li=[]
for i in range (10):
    u=r**i
    g=a*u
    print(g)
    li.append(g)
c=0
for j in range (0,len(li)):
    c=c+li[j]

print(c)


a=0
b=1
c=0
for i in range (8):
    c=a+b
    a=b
    b=c
    print (c)




i=2
c=0
n=int(input("llo"))
if n>1:
    for i in range(i,n):
        if n%i==0:
            c=1
    if c==0:
        print("prime")
    else:
        print("composite")
            
