## wap to evaluate the sum of positive integers

num = int(input("Enter number: "))
count = 0
for i in range(1,num+1):
    count += i
    print("sum: ",count)