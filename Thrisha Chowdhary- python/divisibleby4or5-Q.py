## 6.
## wap to check whether a given number is divisible by 4 or 5


num = int(input("Enter number: "))
if num % 4 ==0 or num % 5 == 0:
    print(f"{num} is divisible by 4 or 5")
else:
    print(f"{num} is not divisible either by 4 or 5")