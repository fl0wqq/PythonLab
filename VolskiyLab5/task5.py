product = 1

while True:
    num = float(input("Введіть число: "))

    if num < 0:
        break

    if num > 0:
        product *= num

print("Добуток додатніх чисел:", product)