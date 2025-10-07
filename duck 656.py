a=int(input("num"))

li=[]
for i in range(1,a+1):
    t=i
    while(t>0):
        c=t%10
        if c==0:
            li.append(i)
            break

        t=t//10
        
       
       
    

li.sort()
print(li)
    
