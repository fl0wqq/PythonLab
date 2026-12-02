max_num = None

for i in range(10):
    num = float(input(f"Введіть число {i + 1}: "))
    if max_num is None or num > max_num:
        max_num = num

print("Найбільше число:", max_num)