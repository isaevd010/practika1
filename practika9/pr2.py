amount = 0
name = ""

while not name == "Левон":
    name = input("Введите имя: ")
    if name == "Александра":
        amount = 0
    else:
        amount += 1

print("Количество участников между Александрой и Левоном: ", amount - 1)