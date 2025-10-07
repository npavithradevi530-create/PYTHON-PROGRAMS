#odd or even
a=int(input("enter the number"))
print(a)
if(a%2==0):
      print("even")
else:
      print("odd")



#positive 0r negative

a=int(input("number "))
print(a)
if(a>=0):
    print("positive")
else:
    print("negative")



#voter eligible or not
a=int(input("age"))
print(a)
if(a>=18):
    print("eligible to vote")
else:
    print("not eligible to vote")



#
a=10
b=6
c=a*10+b
print(c)


#sum of didits
a=int(input("num"))
temp=a
sum=0
d=temp%10
while(temp>0):
    d=temp%10
    sum=sum+d
    temp=temp//10

    
print(sum)


#amstrong  number
a = int(input("enter the no"))
print(a)
temp=a
sum=0
while(temp>0):
      d=temp%10
      d=d*d*d
      sum=sum+d
      temp=temp//10

if(sum==a):
      print("amstrong number")
else:
      print("not amstrong number")


      
    
#fibrinosi
a=int(input("no"))
t1=0
t2=1
print(t1)
print(t2)
while(b<=a):
      c=t1+t2
      t1=t2
      t2=c
      b+=1
      print(c)



#palindrome      

s=int(input("num"))
temp=s
rev=0
while(temp>0):
   d=temp%10
   rev=rev*10+d
   temp=temp//10

if(rev==s):
      print("num is palindrome")
else:
      print("not a palindrome")



#largest of three numbers
a=int(input("a"))
b=int(input("b"))
c=int(input("c"))
print(a)
print(b)
print(c)
if(a>b and a>c):
      print("a is greater")
elif(b>a and b>c):
      print("b is greater")
else:
      print("c is greater")


#factorial

a=int(input("no"))
h=1
while(a>0):
      h=h*a
      a=a-1


print(h)

#sum n natural number

a=int(input("no"))
print (a)
i=1
sum=0
while(i<=a):
      sum=sum+a
      a=a-1

print(sum)

#prime number

a=int(input(" nmb"))
x=2
n=1
while(x<=a):
     if(a%x==0):
        n=0
        print("not a prime")

     else:
        print(" prime")





































      
      
      































      
      
