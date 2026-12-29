# лабораторная работа 13(20 вариант)
# задание 1
d = {}
for i in range(7):
    name = input()
    colvo = int(input())
    d[name] = colvo
print(d)
# задание 2
d2 = d.items()
cluch = list(d.keys())
for x,y in d2:
    print(x,y) # - пары ключ-значение
print(f'ключи {cluch}') # -  список ключей
inf = input()
if inf in d:
    print('фирма есть')
else:
    print('фирмы нет')
# задание 3
new = {}
for x,y in d.items():
    if y not in new:
        new[y] = x
    else:
        new[y].append(x)
print(new)
