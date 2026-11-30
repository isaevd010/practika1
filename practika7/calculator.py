num_1 = float(input("Введите первое число: "))
operation = input("Введите операцию: ")
num_2 = float(input("Введите второе число: "))
result = 0

match operation:
    case "*":
        result = num_1 * num_2
        print(f"{num_1} {operation} {num_2} = {result}")
    case "+":
        result = num_1 + num_2
        print(f"{num_1} {operation} {num_2} = {result}")
    case "-":
        result = num_1 - num_2
        print(f"{num_1} {operation} {num_2} = {result}")
    case "/":
        if num_2 == 0:
            print("Нельзя делить на ноль")
        else:
            result = num_1 / num_2
            print(f"{num_1} {operation} {num_2} = {result}")
    case _:
        print("Неизвестная операция")
