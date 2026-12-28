IP = input("Введите ip: ")
count = 0
IP_list = IP.split('.')

for address in IP_list:
    if 0 <= int(address) <= 255:
        count += 1
if count == 4:
    print("ДА")
else:
    print("НЕТ")



