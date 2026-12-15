import os

TAX_RATE = 0.13
items = []

while True:
    name = input("Enter item name (blank or 0 to finish): ").strip()
    if name == "" or name == "0":
        break

    price_input = input(f"Enter price for {name} (blank or 0 to finish): ").strip()
    if price_input == "" or price_input == "0":
        break

    try:
        price = float(price_input)
    except ValueError:
        print("Invalid price. Try again.")
        continue

    if price == 0:
        break

    items.append((name, price))

subtotal = sum(price for _, price in items)
taxes = round(subtotal * TAX_RATE, 2)
total = round(subtotal + taxes, 2)

receipt = os.path.join(os.path.dirname(__file__), "receipt.txt")
with open(receipt, "w") as f:
    f.write("--- Welcome to Wendy's ---\n")
    f.write("Wendy's Store # 12345\n")
    f.write("Server: Chicken\n")
    f.write("-" * 26 + "\n")
    f.write(f"{'ITEM':<20}{'PRICE':>6}\n")
    for name, price in items:
        f.write(f"{name:<20}{price:>6.2f}\n")
    f.write("-" * 26 + "\n")
    f.write(f"{'Subtotal':<20}{subtotal:>6.2f}\n")
    f.write(f"{'Taxes':<20}{taxes:>6.2f}\n")
    f.write(f"{'Total':<20}{total:>6.2f}\n")
    f.write("Thank you for shopping at Wendy's, enjoy.\n")