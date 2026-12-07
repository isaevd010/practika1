import random

random_num = (random.randint(1, 10))
for i in range(3):
    num = int(input("Введите число для угадывания: "))
    if num == random_num:
        print("Ты угадал")
        break
    elif i == 2:
        print("Ты не угадал")
        break
    elif num > random_num:
        print("Меньше")
    elif num < random_num:
        print("Больше")