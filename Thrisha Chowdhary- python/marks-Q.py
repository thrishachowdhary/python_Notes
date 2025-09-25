## wap to assign grades for the given marks if the marks is above 90 then grade is A, if marks is above 80 then grade is B, if the marks above 70 then grade is C, if the marks is above 60 then grade is D, if the marks is below 60 then grade is F.

marks = int(input("Enter marks: "))
if marks > 90:
    print("grade A")
elif marks > 80:
    print("grade B")
elif marks > 70:
    print("grade C")
elif marks > 60:
    print("grade D")
else:
    print("fail")