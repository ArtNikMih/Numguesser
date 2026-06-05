from random import *
def is_valid(n, rb):
    if n.isdigit():
        if 1 <= int(n) <= rb:
            return True
    return False
def game(rb):
    cnt = 0
    m = randint(1, rb)
    while True:
        n = input(f'Введите число от 1 до {rb}: ')
        if is_valid(n, rb):
            cnt += 1
            n = int(n)
            if n == m:
                print('Вы угадали, поздравляем!')
                break
            elif n < m:
                print('Ваше число меньше загаданного, попробуйте еще разок')
            else:
                print('Ваше число больше загаданного, попробуйте еще разок')
        else:
            print(f'А может быть все-таки введем целое число от 1 до {rb}?')
    print(f'Ваше число попыток:{cnt}.')

print('Добро пожаловать в числовую угадайку')
while True:
    while True:
        an = input('Хотите ли вы ввести правую границу? Введите ДА или НЕТ: ')
        if an in ('ДА', 'НЕТ'):
            break
        else:
            print('Введите ДА или НЕТ.')
    if an == 'НЕТ':
        g = 100
    else:
        while True:
            g = input('Введите правую границу: ')
            if g.isdigit():
                break
            else:
                print('Введите именно число.')
    game(int(g))
    while True:
        an = input('Хотите ли вы сыграть ещё раз? Введите ДА или НЕТ: ')
        if an in ('ДА', 'НЕТ'):
            break
        else:
            print('Введите ДА или НЕТ.')
    if an == 'НЕТ':
        break
print(f'Спасибо, что играли в числовую угадайку.')
