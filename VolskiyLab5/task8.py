while True:
    number1 = input()
    if number1 == "exit": break

    operation = input()
    if operation == "exit": break

    number2 = input()
    if number2 == "exit": break

    number1 = float(number1)
    number2 = float(number2)

    if operation == "+":
        final_number = number1 + number2
    elif operation == "-":
        final_number = number1 - number2
    elif operation == "*":
        final_number = number1 * number2
    elif operation == "/":
        if number2 != 0:
            final_number = number1 / number2
        else:
            print("Помилка: на нуль ділити не можна!")
            continue
    else:
        print("Невідома операція!")
        continue

    print("Результат:", final_number)