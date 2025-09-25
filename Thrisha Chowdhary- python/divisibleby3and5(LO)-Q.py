## 3
## wap to check whether the given number is divisible by 3 and 5 using logical operators(and,or)

## AND
num = int(input("Enter num: "))
if num % 3 == 0 and num % 5 == 0:
    print(f"{num} is divisible by 3 and 5")
else:
    print(f"{num} is not divisible either by 3 and 5")


## OR
num = int(input("Enter num: "))
if num % 3 == 0 or num % 5 == 0:
    print(f"{num} is divisible by 3 or 5")
else:
    print(f"{num} is not divisible either by 3 or 5")

