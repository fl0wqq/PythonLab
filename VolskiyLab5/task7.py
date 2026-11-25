secret_code = "1234"

code = input("Введіть секретний код: ")

while code != secret_code:
    print("Неправильний код! Спробуйте ще раз.")
    code = input("Введіть секретний код: ")

print("Правильний код!")