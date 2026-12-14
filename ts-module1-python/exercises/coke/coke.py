amount_due = 50
while amount_due > 0:
    coin = int(input("Enter a coin: "))
    if coin in [25, 10, 5]:
        amount_due -= coin
        print(f"Amount Due: ${amount_due}")
        if amount_due <= 0:
            print(f"Change owed: ${abs(amount_due)}")
    else:
        print("Invalid coin. Enter coin range of 25, 10, 5 cents.")