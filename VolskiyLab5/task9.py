tickets = int(input("Скільки квитків потрібно купити? "))

ticket_count = 0
total_price = 0

while ticket_count < tickets:
    age = int(input("Введіть вік покупця: "))
    row = int(input("Введіть номер ряду: "))
    
    if age >= 13:
        price = 200
    elif age >= 3:
        price = 100
    else:
        price = 0

    if row == 1:
        price = price * 1.2

    print("Вартість квитка:", price, "грн")
    total_price += price
    ticket_count+=1

print("Загальна вартість квитків:", total_price, "грн")