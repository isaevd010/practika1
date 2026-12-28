budget = 1000
price_bull = 100
price_cow = 50
price_calf = 5

for t in range(1, (budget // price_calf) + 1):
    for k in range(1, (budget // price_cow) + 1):
        for b in range(1, (budget // price_bull) + 1):
            if price_bull * b + price_cow * k + price_calf * t == budget:
                print(f"Столько быков, коров и телят можно купить ровно на 100 рублей: быков = {b}, коров = {k}, телят = {t}")
                exit()
