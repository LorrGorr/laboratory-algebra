import numpy as np

A = [[1.0, 1.0, 2.0], [2.0, 3.0, 1.0], [3.0, 2.0, 4.0]]
matrix_A = np.array(A)
b = np.array([[7.0], [8.0], [14.0]])
A_b = np.array([[1.0, 1.0, 2.0, 7.0], [2.0, 3.0, 1.0, 8.0], [3.0, 2.0, 4.0, 14.0]])

det_A = np.linalg.det(matrix_A)
rank_A = np.linalg.matrix_rank(matrix_A)
rank_A_b = np.linalg.matrix_rank(A_b)

print("Определитель: ", det_A)
print("Ранг матрицы A: ", rank_A)

if rank_A != rank_A_b:
    print('Система не совместна')
else:
    x = np.linalg.solve(matrix_A, b)
    print("Решение системы линейных уравнений: ", x)
    matrix_X = np.array(x)
    if (np.dot(matrix_A, matrix_X) == b).all:
        print("Проверка выполнена верно ")
    else: print("Проверка выдаёт ошибку")

