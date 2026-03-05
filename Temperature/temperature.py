print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")
choice = int(input("Your choice? = "))

if choice == 1:
    celsius = float(input("Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"Fahrenheit = {fahrenheit}")
elif choice == 2:
    fahrenheit = float(input("Fahrenheit: "))
    celsius = (fahrenheit - 32) * 5/9
    print(f"Celsius = {celsius}")
else:
    print("Invalid")