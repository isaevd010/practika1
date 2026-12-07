num = int(input("Введите число: "))
result = 0

for i in range (1, num + 1):
    if i % 2 == 0:
        result = result - i
    else:
        result = result + i
print(result)



