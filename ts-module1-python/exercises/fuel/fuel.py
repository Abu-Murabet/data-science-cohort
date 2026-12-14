try:
    fuel = input("Enter a fraction (a/b) representing fuel remaining: ")
    a, b = fuel.split("/")
    a = int(a)
    b = int(b)
    fuel_percentage = (a / b) * 100
except ValueError:
    print("Error: Please enter a valid fraction in the format a/b.")
except ZeroDivisionError:
    print("Error: the denominator cannot be zero.")
else:
    if fuel_percentage <= 1:
        print("E")
    elif fuel_percentage < 99:
        print(f"{fuel_percentage:.1f}%")
    else:
        print("F")