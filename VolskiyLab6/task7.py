text = input("Введіть рядок: ")
result = ""

for index in range(len(text)):
    if index % 2 == 0:
        result += text[index]

print("Результат:", result)