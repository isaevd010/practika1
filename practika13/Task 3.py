file_name = input('Введите полное расположение файла: ')
names = file_name.split('\\')

for name in names:
    print(name)