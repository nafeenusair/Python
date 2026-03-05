num = input("Enter your credit card number: ")
num = num.replace("-", "")
num = num.replace(" ", "")
num = num[::-1]
total_odd = 0
total_double = 0

for x in num[::2]:
    total_odd += int(x)

for x in num[1::2]:
    x = 2 * int(x)
    if x >= 10:
        total_double += ((x % 10) + 1)
    else:
        total_double += x

total = total_double + total_odd

if total % 10 == 0:
    print("The Credit Card is Valid")
else:
    print("The Credit Card is not Valid")