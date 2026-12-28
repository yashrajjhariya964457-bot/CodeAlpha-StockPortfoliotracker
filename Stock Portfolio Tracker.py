"""CodeAlpha Task 2: Stock Portfolio Tracker"""

STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 125,
}


def get_portfolio():
    portfolio = {}
    print("\nAvailable Stocks:")
    print("-" * 30)
    for name, price in STOCK_PRICES.items():
        print(f"  {name:<6} → ${price}")
    print("-" * 30)
    print("Type stock name and quantity. Type 'Done' when finished.\n")

    while True:
        name = input("Stock name: ").strip().upper()
        if name == "DONE":
            break
        if name not in STOCK_PRICES:
            print("❌ Stock not available. Please choose from the list.\n")
            continue

        qty_text = input("Quantity: ").strip()
        if not qty_text.isdigit() or int(qty_text) <= 0:
            print("❌ Please enter a valid positive number.\n")
            continue

        qty = int(qty_text)
        portfolio[name] = portfolio.get(name, 0) + qty
        print(f"✅ Added {qty} shares of {name}\n")

    return portfolio


def build_report(portfolio):
    lines = []
    lines.append("=" * 45)
    lines.append("         STOCK PORTFOLIO SUMMARY")
    lines.append("=" * 45)
    lines.append(f"{'Stock':<8} {'Qty':>6} {'Price':>8} {'Value':>12}")
    lines.append("-" * 45)

    total = 0
    total_shares = 0

    for name, qty in portfolio.items():
        price = STOCK_PRICES[name]
        value = price * qty
        total += value
        total_shares += qty
        lines.append(f"{name:<8} {qty:>6} ${price:>7} ${value:>11}")

    lines.append("-" * 45)
    lines.append(f"{'Total Shares:':<25} {total_shares}")
    lines.append(f"{'Total Investment:':<25} ${total}")
    lines.append("=" * 45)

    return "\n".join(lines), total


def main():
    print("\n=== STOCK PORTFOLIO TRACKER ===")
    portfolio = get_portfolio()

    if not portfolio:
        print("\nNo stocks added. Exiting...")
        return

    report, total = build_report(portfolio)
    print("\n" + report)

    save = input("\nDo you want to save the report? (y/n): ").strip().lower()
    if save == "y":
        with open("portfolio.txt","w") as f:
            f.write(report + "\n")
        print("✅ Saved ")


if __name__ == "__main__":
    main()