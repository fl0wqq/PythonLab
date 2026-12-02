def calculate_profit(amount, percent, period):
    if amount == 0 or percent == 0 or period == 0:
        return 0

    current_amount = amount
    for i in range(period):
        current_amount += current_amount * (percent / 100)

    profit = current_amount - amount
    return round(profit) if round(profit, 2) % 1 == 0 else round(profit, 2)


amount = float(input("Введіть початкову суму: "))
percent = float(input("Введіть річну відсоткову ставку (%): "))
period = int(input("Введіть кількість років: "))

print("Чистий прибуток:", calculate_profit(amount, percent, period))