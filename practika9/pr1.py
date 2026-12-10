num = int(input("Введите число: "))
amount = 1

while not amount == num + 1:
    if ((5 <= amount <= 9) or (17 <= amount <= 37) or (78 <= amount <= 87)):
        amount += 1
    else:
        print(amount)
        amount += 1