not_five_num = ["1", "2", "3", "4"]
five_num = ["5"]
count = 0

while True:
    num = input("Введите оценку от 1 до 5: ")
    if num in five_num:
        count += 1
    elif num in not_five_num:
        count = count
    else:
        break

print("Число пятерок:", count)
