input("welcome note calcule :")
print("devlopper yahyaaa lking")
smya=str(input("name : "))
n1=float(input("note arabe : "))
n2=float(input("note math : "))
n3=float(input("note fisic : "))
total= ( n1 + n2 + n3 ) / 3
if total>=10:
    print(f"good {smya} your average is : {total}")
elif total<=9:
    print(f"poor {smya} your average is : {total}")
elif total>=18 :
    print(f"excellent {smya} your average is : {total}")