import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IN_FILE = os.path.join(BASE_DIR, 'Городничев_Андрей_Александрович_У-263_vvod.txt')
OUT_FILE = os.path.join(BASE_DIR, 'Городничев_Андрей_Александрович_У-263_vivod.txt')

with open(IN_FILE, 'r', encoding='utf-8') as f:
    lines = [line.split() for line in f if line.strip()]

pos = 0
n1 = int(lines[pos][0]); pos += 1
A = [list(map(int, lines[pos + i])) for i in range(n1)]
pos += n1

n2, m2 = map(int, lines[pos]); pos += 1
B = [list(map(float, lines[pos + i])) for i in range(n2)]


def matrix_to_str(M):
    return '\n'.join(' '.join(map(str, row)) for row in M)


# ---------- Задание 1: симметричность относительно главной диагонали ----------
symmetric = True
for i in range(n1):
    for j in range(i + 1, n1):
        if A[i][j] != A[j][i]:
            symmetric = False

# ---------- Задание 2: максимальный элемент в левый верхний угол ----------
imax, jmax = 0, 0
for i in range(n2):
    for j in range(m2):
        if B[i][j] > B[imax][jmax]:
            imax, jmax = i, j

C = [row[:] for row in B]                 # копия, исходную не портим
C[0], C[imax] = C[imax], C[0]             # переставляем строки
for row in C:                             # переставляем столбцы
    row[0], row[jmax] = row[jmax], row[0]

# ---------- вывод в файл ----------
with open(OUT_FILE, 'w', encoding='utf-8') as f:
    f.write('Задание 1\nИсходная матрица:\n' + matrix_to_str(A) + '\n')
    if symmetric:
        f.write('Матрица симметрична относительно главной диагонали\n')
    else:
        f.write('Матрица НЕ симметрична относительно главной диагонали\n')

    f.write('\nЗадание 2\nИсходная матрица:\n' + matrix_to_str(B) + '\n')
    f.write(f'Наибольший элемент {B[imax][jmax]} находился в позиции '
            f'[{imax}][{jmax}]\n')
    f.write('Матрица после перестановки строк и столбцов:\n'
            + matrix_to_str(C) + '\n')

print('Готово, результат записан в', OUT_FILE)