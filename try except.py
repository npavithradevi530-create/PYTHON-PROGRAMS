a="hello"
try:
    print("hello")
    a1=int(a)
    print("there")
except:
    a1=-1
    print("np")
print("a1",a1)
b="123"
try:
    b1=int(b)
except:
    b1=-1
print("b1",b1)


i=input("enter a num")
try:
    o=int(i)
except:
    o=-1
if o>0:
    print("yeah")
else:
    print("not a num")
