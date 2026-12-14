greeting = input("Welcome to  Ts-Academy Micro-finance bank: ").strip().lower()
if greeting.startswith("hello"):
    print(f"Thanks for saying {greeting}. You are eligible for $0")
elif greeting.startswith("h"):
    print(f"Thanks for saying {greeting}. You are eligible for $20")
else:
    print(f"Thanks for saying {greeting}. You are eligible for $100")
