stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 150,
    "MSFT": 300
}

total = 0

while True:
    stock = input("Enter stock name (AAPL/TSLA/GOOGLE/MSFT): ").upper()

    if stock not in stocks:
        print("Stock not found!")
        continue

    quantity = int(input("Enter quantity: "))

    total += stocks[stock] * quantity

    choice = input("Do you want to add another stock? (yes/no): ").lower()

    if choice == "no":
        break

print("\nTotal Investment Value: $", total)

file = open("investment.txt", "w")
file.write("Total Investment Value: $" + str(total))
file.close()

print("Result saved in investment.txt")