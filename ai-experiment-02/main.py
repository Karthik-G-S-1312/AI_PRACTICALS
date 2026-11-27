"""Experiment 2: Electricity billing using slab rates."""

def calculate_bill(units):
    if units <= 100:
        return units * 1.50
    if units <= 200:
        return 100 * 1.50 + (units - 100) * 2.50
    if units <= 500:
        return 100 * 1.50 + 100 * 2.50 + (units - 200) * 4.00
    return 100 * 1.50 + 100 * 2.50 + 300 * 4.00 + (units - 500) * 6.00

customers = int(input("Enter number of customers: "))
for _ in range(customers):
    name = input("Enter customer name: ")
    units = float(input("Enter units consumed: "))
    print(f"Electricity bill for {name}: Rs. {calculate_bill(units):.1f}")
