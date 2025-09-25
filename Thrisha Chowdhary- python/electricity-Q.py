## wap that takes an input the number of electricity units consume. Calculate the bill based on the following rules.
## 1 to 100 units --> $5 per unit
## 101 to 200 units --> $7 per unit
## 201 and above --> $10 per unit
## Finally print the bill amount

units = int(input("Enter the units: "))
if units < 101:
    print("$5 per unit")
elif units < 201:
    print("$7 per unit")
else:
    print("$10 per unit")