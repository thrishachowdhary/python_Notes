## Loops: when we want to repeat same lines of code multiple time we use loops

## FOR loop
# for i in range(1,7):
#     # print(i)
#     print(i+1)

## i = 1
## 1st-------1 ==> i=1
## 2nd-------1 ==> i=2
## 3rd-------1 ==> i=3
## 4th-------1 ==> i=4
## 5th-------1 ==> i=5
## 6th-------1 ==> i=6


## WHILE loop
# count = 0
# while count <= 10:
#     print(count)
#     count+=1          #count=count+1


marks = 10
while marks != 0:
    marks = int(input("Enter marks: "))
    if marks > 90:
        print("garde A")
    elif marks > 80:
        print("grade B")
    elif marks > 50:
        print("grade C")
    else:
        print("fail")