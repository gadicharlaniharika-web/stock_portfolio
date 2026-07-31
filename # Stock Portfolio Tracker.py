# Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 330,
    "AMZN": 150
}

total_investment = 0

print("====================================")
print("     STOCK PORTFOLIO TRACKER")
print("====================================")

while True:
    stock = input("\nEnter Stock Symbol (or type 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not found! Available stocks:", ", ".join(stock_prices.keys()))
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock}: "))

        investment = stock_prices[stock] * quantity
        total_investment += investment

        print(f"{stock} Price: ${stock_prices[stock]}")
        print(f"Investment Value: ${investment}")

    except ValueError:
        print("Please enter a valid quantity.")

print("\n====================================")
print(f"Total Investment Value: ${total_investment}")
print("====================================")

# Save result to a text file
with open("portfolio_summary.txt", "w") as file:
    file.write("STOCK PORTFOLIO SUMMARY\n")
    file.write("=========================\n")
    file.write(f"Total Investment Value: ${total_investment}\n")

print("Portfolio summary has been saved to 'portfolio_summary.txt'.")