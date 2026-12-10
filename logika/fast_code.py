n = int(input("Введите целое число: "))

div_2 = n // 2
div_3 = n // 3
div_5 = n // 5
div_6 = n // 6
div_10 = n // 10
div_15 = n // 15
div_30 = n // 30

count = n - (div_2 + div_3 + div_5) + (div_6 + div_10 + div_15) - div_30

print(f"Количество чисел: {count}")
