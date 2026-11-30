month = int(input("Введите номер месяца: "))

match month:
    case 12 | 1 | 2:
        print(f"{month} месяц это Зима ❄️")
    case 3 | 4 | 5:
        print(f"{month} месяц это Весна 🌿")
    case 6 | 7 | 8:
        print(f"{month} месяц это Лето 🏖️")
    case 9 | 10 | 11:
        print(f"{month} месяц это Осень 🍁")
    case _:
        print("Ошибка ввода")
