meal_price = input("What is the price of a meal: ")
tip_percent = input("What is the percentage of the tip: ")

def dollars_to_float(meal_price):
    return float(meal_price[1:])
def percent_to_float(tip_percent):
    return float(tip_percent[:-1]) / 100
meal = dollars_to_float(meal_price)
tip = percent_to_float(tip_percent)

tip_amount = meal * tip
print(f"The tip amount is: ${tip_amount:.2f}")

