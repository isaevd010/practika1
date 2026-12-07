count = 0
for i in range (10):
    num = int(input("Введите число: "))
    if num % 2 == 0:
        count = count + 1

if count == 10:
    print(f"YES")
else:
    print("NO")



