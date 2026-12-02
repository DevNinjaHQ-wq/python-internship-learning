marks_1=[76,87,32,76,21]

for mark in marks_1:
    if mark>=45:
        print("pass")
    else:
        print("fail")


students_marks=[89,54,32,21,76,43]

print(students_marks)
print(len(students_marks))
print(max(students_marks))
print(min(students_marks))

for mark in students_marks:
    print(mark)


marks_2=[89,45,32,76,21,78,43,90]

sum=0
for mark in marks_2:
    sum+=mark

mean=sum/len(marks_2)
print(mean)

marks=[50, 60, 70, 80, 90]
def calculate_mean(marks):
    total=0
    for mark in marks:
        total+=mark
    return total/len(marks)

print(calculate_mean(marks))



