population = int(input("Введите стартовое количество организмов: "))
percent = int(input("Введите среднесуточное увеличение в процентах : "))
days = int(input("Введите число дней для размножения: "))
percent = percent / 100

for i in range (1, days + 1):
    print(f" На {i} день популяция равна: {int(population)} ")
    population = population + (population * percent)





