numbers = list(map(int, input("Введіть 10 чисел через пробіл: ").split()))

for num in numbers[:10]:
    if num % 2 == 0:
        print("Парне число:", num)