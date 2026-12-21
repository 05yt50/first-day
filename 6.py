print("=====name big or small =====")
print("="*50)
name = str(input("name : "))
a = len(name)
if a <= 5:
    print(f"your name is short : {a} characters")
elif a <= 9 :
    print(f"your name is of medium length : {a} characters")
else:
    print(f"your name is long : {a} characters")