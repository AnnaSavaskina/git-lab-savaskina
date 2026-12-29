# лабораторная работа 16


# задание 1

file1 = 'text.txt'
try:
    with open(file1,'r') as file:
        line = file.readlines()
        if len(line) > 0:
            with open(file1,'w') as file:
                file.writelines(line[1:])
            print(f'Первая строка удалена из {file1}')
        else:
            print('Файл был пустым')
except Exception as e:
    print(f'произошла ошибка {e}')
# задание 2
new  = 'symola.txt'
file2 = 'text1.txt'
try:
    with open(file2,'r') as file:
        t = file.read()
    newfile1 = set(t)
    sortn = sorted(newfile1,key = ord)
    with open(new,'w') as file:
        file.write(''.join(sortn))
    print(f'символы записаны в {new}')
except Exception as e:
    print(f'Произошла ошибка {e}')

