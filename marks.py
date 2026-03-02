stu=input("enter a name:")
marks=int(input("enter marks:"))
if marks>=90:
    grade="A+"
elif marks>=80:
    grade="A"
elif marks>=70:
    grade="B+"
elif marks>=60:
    grade="B"
else:
    grade="waste guy"
print("name:",stu)
print("marks:",marks)
print("pantru grade:",grade)