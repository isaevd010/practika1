num = int(input("Введите число"))
coins = 0

while num >= 25:
    coins += 1
    num -= 25

while num >= 10:
    coins += 1
    num -= 10

while num >= 5:
    coins += 1
    num -= 5

while num >= 1:
    coins += 1
    num -= 1

print("Это", coins, "монет")