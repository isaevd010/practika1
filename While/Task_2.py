stop_list = ["стоп", "хватит", "достаточно"]
count = 0

while True:
    word = input("Введите слово: ")
    if word in stop_list:
        break
    else:
        count += 1
print("Количество членов данной последовательности: ", count)
