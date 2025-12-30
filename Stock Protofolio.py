# Stock Portfolio Program

portfolio = {}   # dictionary to store stock name and quantity

while True:
    print("\nStock Portfolio Menu")
    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Exit")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        stock = input("Enter stock name: ").upper()
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price per stock: "))

        portfolio[stock] = portfolio.get(stock, 0) + quantity

        print("Stock added successfully")

    elif choice == "2":
        if not portfolio:
            print("Portfolio is empty")
        else:
            total_value = 0
            print("\nYour Portfolio:")
            for stock, qty in portfolio.items():
                print(stock, ":", qty, "shares")
            print("Portfolio displayed")

    elif choice == "3":
        print("Exiting Stock Portfolio Program")
        break

    else:
        print("Invalid choice")