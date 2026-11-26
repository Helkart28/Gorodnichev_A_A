#блок А задание 4
def digit_sum(n):
    if n == 0:
        return 0
    return n % 10 + digit_sum(n // 10)

N = int(input('Введите натуральное число N: '))
print('Сумма цифр:', digit_sum(N))

#блок Б задание 1
def max_sequence():
    x = int(input())
    if x == 0:
        return 0
    return max(x, max_sequence())

print('Вводите числа по одному в строке, завершите вводом 0:')
print('Наибольшее:', max_sequence())
