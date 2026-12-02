string = ""

for index in range(9):
    if index>4:
        string = string[:-1]
    else:
        string += "*"
    print(string)