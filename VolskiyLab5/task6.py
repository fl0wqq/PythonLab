total=0
count=0

while True:
    number = float(input("Введіть число: "))

    if number == 0: 
        break

    count+=1
    total+=number

if count > 0:
    print("Середнє значення:", total / count)
else:
    print("Числа не були введені.")