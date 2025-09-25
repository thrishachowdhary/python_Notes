## 7.
## wap that takes the user weight and calculate their BMI. Then catagerize their BMI.
## a) under weight ---> below 50
## b) normal weight ---> 50-80
## c) over weight ---> 80 and above


weight = int(input("Enter a weight: "))
if weight < 50:
    print("under weight")
elif weight < 80:
    print("normal weight")
else: 
    print("over weight")