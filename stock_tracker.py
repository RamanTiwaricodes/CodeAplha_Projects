"""
CodeAlpha - Task 2: Stock Portfolio Tracker
Calculates total investment based on hardcoded stock prices and user input.
"""

import csv
from datetime import datetime

# Hardcoded stock prices (per share, in USD)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 410,
    "AMZN": 175,
    "META": 470,
    "NFLX": 640,
}


def show_available_stocks():
    print("\nAvailable stocks and prices (per share):")
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol}: ${price}")
    print()


def get_portfolio():
    portfolio = {}
    print("Enter stock symbol and quantity (type 'done' as symbol to finish).")

    while True:
        symbol = input("Stock symbol: ").strip().upper()
        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print(f"'{symbol}' not found in price list. Try again.\n")
            continue

        try:
            quantity = int(input(f"Quantity of {symbol}: ").strip())
            if quantity < 0:
                raise ValueError
        except ValueError:
            print("Please enter a valid non-negative whole number.\n")
            continue

        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print(f"Added {quantity} shares of {symbol}.\n")

    return portfolio


def calculate_investment(portfolio):
    breakdown = {}
    total = 0
    for symbol, quantity in portfolio.items():
        value = STOCK_PRICES[symbol] * quantity
        breakdown[symbol] = value
        total += value
    return breakdown, total


def save_report(portfolio, breakdown, total, filename="portfolio_report.csv"):
    with open(filename, mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Stock Portfolio Report"])
        writer.writerow(["Generated on", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
        writer.writerow([])
        writer.writerow(["Symbol", "Quantity", "Price per Share", "Total Value"])
        for symbol, quantity in portfolio.items():
            writer.writerow([symbol, quantity, STOCK_PRICES[symbol], breakdown[symbol]])
        writer.writerow([])
        writer.writerow(["Total Investment", "", "", total])
    print(f"Report saved to {filename}")


def main():
    print("=" * 50)
    print("Stock Portfolio Tracker")
    print("=" * 50)

    show_available_stocks()
    portfolio = get_portfolio()

    if not portfolio:
        print("No stocks entered. Exiting.")
        return

    breakdown, total = calculate_investment(portfolio)

    print("\n--- Portfolio Summary ---")
    for symbol, quantity in portfolio.items():
        print(f"{symbol}: {quantity} shares x ${STOCK_PRICES[symbol]} = ${breakdown[symbol]}")
    print(f"\nTotal Investment Value: ${total}")

    save_choice = input("\nSave report to CSV file? (y/n): ").strip().lower()
    if save_choice == "y":
        save_report(portfolio, breakdown, total)

    print("\nThank you for using Stock Portfolio Tracker!")


if __name__ == "__main__":
    main()
