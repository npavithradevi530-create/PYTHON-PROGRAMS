file=open("nithiya.txt","w")
file.write("phython is a amazing ")
file.close()
file=open("nithiya.txt","r")
file2=open("men.txt","w")
x=file.read()
print(len(x.split()))
file2.write(x)
print(x)
file.close()
file2.close()       
            
            
