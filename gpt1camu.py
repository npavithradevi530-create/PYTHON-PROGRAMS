def merge_string(a,b):
    
    i,j=0,0
    while i<len(a) or j<len(b):
        if i<len(a):
            print(a[i],end="")
            i=i+1
        if j<len(b):
            print(b[j],end="")
            j=j+1
           

a="ab"
b="pqrs"
output=merge_string(a,b)

