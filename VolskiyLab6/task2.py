a = int(input("Введіть ціле число A: "))
b = int(input("Введіть ціле число B: "))

if a < b:
    for i in range(a, b + 1):
        print(i, end=" ")
elif a > b:
    for i in range(a, b - 1, -1):
        print(i, end=" ")
else:
    print(a)
print()