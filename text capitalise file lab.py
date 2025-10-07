f=open("nithiya...txt","r")

for lines in f:
       l=lines.title()
       f=open("nithiya...txt","w")
       f.write(l)
       print(l)
    
f.close()
       
