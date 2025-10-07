def second_largest(li):
    max=li[0]
    secmax=li[1]
    for j in range(2,len(li)):
        if li[j]>max:
            secmax=max
            max=li[j]
            
        elif li[j]>secmax:
            secmax=max
            
                
                
            
                
    return secmax            

li=[]
n=int(input("enter  no of values"))
for i in range(n):
      li.append(int(input("enter the value for list:")))

print(second_largest(li))
