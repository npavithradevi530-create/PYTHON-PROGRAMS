li=[0,1,2],[1,2,3],[2,4,5]
for i in range(0,3):
    for j in range(0,3):
        print(li[i][j],end=" ")
    print()


for i in range(0,3):
    for j in range(i,j+3):
        print(j,end=" ")

    print()
li=[0,1,2],[1,2,3],[2,4,5]
li1=[1,2,3],[6,6,9],[9,13,13]
for i in range(0,3):
    for j in range(0,3):
        print(li[i][j] + li1[i][j],end=" ")
    print()          
    
        
