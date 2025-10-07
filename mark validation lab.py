def mark_validaton(a):
    if a<=100 and a>=0:
        return "valid"
    else :
        return "invalid"


a=int(input("enter the mark"))
print(mark_validaton(a))
    
