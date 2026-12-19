import csv
import os
from datetime import datetime

portfolio = {}

def add_stock():
    print("\n========== ADD STOCK ==========")

    ticker = input("Enter stock ticker: ").upper().strip()

    if not ticker.isalpha():
        print("Invalid ticker symbol!")
        return

    try:
        buy_price = float(input("Enter purchase price: ₹"))
        quantity = int(input("Enter number of shares: "))
        current_price = float(input("Enter current price: ₹"))

        if buy_price <= 0 or current_price <= 0 or quantity <= 0:
            print("Values must be greater than zero!")
            return

        if ticker in portfolio:
            print("Stock already exists! Updating holding.")
            old = portfolio[ticker]
            total_qty = old["quantity"] + quantity
            total_investment = (
                old["buy_price"] * old["quantity"]
                + buy_price * quantity
            )
            portfolio[ticker] = {
                "buy_price": total_investment / total_qty,
                "quantity": total_qty,
                "current_price": current_price
            }
        else:
            portfolio[ticker] = {
                "buy_price": buy_price,
                "quantity": quantity,
                "current_price": current_price
            }

        print("\nStock added successfully!")

    except ValueError:
        print("Please enter valid numeric values!")


def view_portfolio():
    if not portfolio:
        print("\nYour portfolio is empty!")
        return

    print("\n" + "=" * 85)
    print("                 STOCK PORTFOLIO SUMMARY")
    print("=" * 85)

    print(f"{'Ticker':<12}{'Quantity':<10}{'Buy Price':<14}"
          f"{'Current':<14}{'Profit/Loss':<16}{'Return %':<12}")

    print("-" * 85)

    total_invested = 0
    total_value = 0

    for ticker, stock in portfolio.items():

        invested = stock["buy_price"] * stock["quantity"]
        value = stock["current_price"] * stock["quantity"]

        profit = value - invested
        percentage = (profit / invested) * 100

        total_invested += invested
        total_value += value

        print(
            f"{ticker:<12}"
            f"{stock['quantity']:<10}"
            f"₹{stock['buy_price']:<13.2f}"
            f"₹{stock['current_price']:<13.2f}"
            f"₹{profit:<15.2f}"
            f"{percentage:.2f}%"
        )

    overall_profit = total_value - total_invested

    print("-" * 85)
    print(f"Total Investment : ₹{total_invested:.2f}")
    print(f"Current Value    : ₹{total_value:.2f}")
    print(f"Total Profit/Loss: ₹{overall_profit:.2f}")

    if total_invested:
        print(f"Overall Return   : {(overall_profit / total_invested) * 100:.2f}%")

    print("=" * 85)


def export_csv():

    if not portfolio:
        print("\nNo stocks available to export!")
        return

    filename = "portfolio_summary.csv"

    with open(filename, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Ticker",
            "Quantity",
            "Buy Price",
            "Current Price",
            "Invested Amount",
            "Current Value",
            "Profit/Loss",
            "Return Percentage"
        ])

        for ticker, stock in portfolio.items():

            invested = stock["buy_price"] * stock["quantity"]
            value = stock["current_price"] * stock["quantity"]
            profit = value - invested
            percentage = (profit / invested) * 100

            writer.writerow([
                ticker,
                stock["quantity"],
                stock["buy_price"],
                stock["current_price"],
                invested,
                value,
                profit,
                percentage
            ])

    print(f"\nPortfolio exported successfully!")
    print(f"File location: {os.path.abspath(filename)}")


def main():

    print("\n======================================")
    print("       SMART STOCK PORTFOLIO TRACKER")
    print("======================================")

    while True:

        print("\n1. Add Stock")
        print("2. View Portfolio")
        print("3. Export Portfolio to CSV")
        print("4. Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            add_stock()

        elif choice == "2":
            view_portfolio()

        elif choice == "3":
            export_csv()

        elif choice == "4":
            print("\nThank you for using Smart Stock Portfolio Tracker!")
            break

        else:
            print("\nInvalid option! Please select 1-4.")


if __name__ == "__main__":
    main()