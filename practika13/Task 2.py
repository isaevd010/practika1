num = int(input(''))
sym_list = []

for i in range(num):
    inpt_sym = list(input())
    sym_list.extend(inpt_sym)

print(*sym_list, sep = ', ')