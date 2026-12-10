num = int(input("Введите число"))

num_25 = num // 25
num_25_remainder = num % 25
num_10 = num_25_remainder // 10
num_10_remainder = num_25_remainder % 10
num_5 = num_10_remainder // 5
num_5_remainder = num_10_remainder % 5
num_1 = num_5_remainder % 5

coins = num_25 + num_10 + num_5 + num_1

print("Это", coins, "монет")



