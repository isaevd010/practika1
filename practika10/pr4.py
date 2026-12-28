while True:
    num = int(input("Введите натуральное число (0 для выхода): "))
    if num == 0:
        break

    s = str(num)
    last = s[-1]

    c3 = 0
    clast = 0
    ceven = 0
    sum5 = 0
    prod7 = 1
    c05 = 0

    for d in s:
        if d == "3":
            c3 += 1
        if d == last:
            clast += 1
        if int(d) % 2 == 0:
            ceven += 1
        if int(d) > 5:
            sum5 += int(d)
        if int(d) > 7:
            prod7 *= int(d)
        if d == "0" or d == "5":
            c05 += 1

    print(f"""
Количество цифр 3 в числе: {c3}
Сколько раз встречается последняя цифра ({last}): {clast}
Количество чётных цифр: {ceven}
Сумма цифр, больших пяти: {sum5}
Произведение цифр, больших семи: {prod7}
Сколько раз в нём встречаются цифры 0 и 5: {c05}""")
