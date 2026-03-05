weight = int(input("Enter your weight: "))
unit = input("KG or Pound?(K/P): ")

if unit == "K":
    res = weight * 2.20462
    print(f"You're {res} pounds")
elif unit == "P":
    res = weight * 0.453592
    print(f"You're {res} KG")
else:
    print("Wrong unit!")