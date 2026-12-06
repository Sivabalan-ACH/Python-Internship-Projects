import csv

def main():
    rows = []
    print("Pocket Portfolio")
    try:
        count = int(input("Number of stocks: "))
        if count < 1:
            raise ValueError
        for _ in range(count):
            name = input("Stock name: ").strip()
            quantity = int(input("Quantity: "))
            buy = float(input("Buy price: "))
            current = float(input("Current price: "))
            if not name or quantity <= 0 or buy < 0 or current < 0:
                raise ValueError
            invested = quantity * buy
            value = quantity * current
            rows.append([name, quantity, buy, current, invested, value,
                         value - invested])
        with open("portfolio.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Buy", "Current",
                             "Investment", "Value", "Profit/Loss"])
            writer.writerows(rows)
        print("Total profit/loss:", round(sum(r[6] for r in rows), 2))
        print("Saved to portfolio.csv")
    except ValueError:
        print("Enter valid positive quantities and nonnegative prices.")

if __name__ == "__main__":
    main()
