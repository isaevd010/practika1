list_num = ""

while True:
    num = int(input("Введите число: "))
    if num % 7 == 0:
        list_num = list_num + str(num) + " "
    else:
        break

print("Данная последовательность:", list_num)
