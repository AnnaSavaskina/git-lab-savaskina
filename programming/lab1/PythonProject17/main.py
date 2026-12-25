# лабораторная работа 17
# задание 1
def f1(q,p = 'MB'):
    """
    функция переводит данные из байтов в заданную единицу измерения
    :param q: число в байтах
    :param p: единица измерения
    :return: переведенное значение в заданную единицу измерения
    """
    d = {'B' : 1,'KB' : 1024, 'MB' : 1024 ** 2,'GB' : 1024 ** 3,'TB' : 1024 ** 4}
    if p not in d:
        return 'такой единицы измерения не существует'
    q1 = q / d[p]
    return q1
print(f1(19283,'KB'))
print(f1.__doc__)
# задание 2
def f2(w,**kwargs):
    """
    функция принимает список строк и применяет к ним методы
    :param w: список строк
    :param kwargs: именнованые аргументы
    :return: новый список обработанных строк
    """
    a = []
    x1 = kwargs.get('strip',True)
    x2 = kwargs.get('lower',True)
    for x in w:
        if x1 == True:
            x = x.strip()
        if x2 == True:
            x = x.lower()
        a.append(x)
    return a
w = ['строки','для','лабораторной','работы']
print(f2(w,strip = True,lower = True))
print(f2.__doc__)
# задание 3
import random
def f3(m):
    """
    функция вовзращает список из квадратов четных чисел из списка m
    :param m: изначальный список чисел
    :return: новый список квадратов
    """
    m1 = [x ** 2 for x in m if x % 2 == 0]
    return m1
m = [random.randint(1,100) for x in range(1,10)]
print(f3(m))
print(f3.__doc__)
