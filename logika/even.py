a = int(input("Введите А: "))
b = int(input("Введите В: "))
count = b - a + 1

if count % 2 == 0:
    if a % 2 == 1:
        difference = count // 2
    else:
        difference = -(count // 2)
else:
    if a % 2 == 0:
        difference = a + count // 2
    else:
        difference = -(a + count // 2)

print(f"Разность между суммой четных и нечетных чисел: {difference}")
