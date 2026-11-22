
import table

#1 Проверка сумм строк и столбцов
m1 = [[1, 2, 3], [4, 5, 6]]
assert table.row_sums(m1) == [6, 15], "Ошибка в row_sums"
assert table.column_sums(m1) == [5, 7, 9], "Ошибка в column_sums"

#2 Проверка матрицы из одного элемента
m2 = [[7]]
assert table.row_sums(m2) == [7]
assert table.column_sums(m2) == [7]
assert table.diagonal_pattern(1) == [[0]]

#3 Проверка с отрицательными числами
m3 = [[1], [-1], [0]]
assert table.row_sums(m3) == [1, -1, 0]
assert table.column_sums(m3) == [0]

#4 Проверка пустой матрицы
m4 = []
assert table.row_sums(m4) == []
assert table.column_sums(m4) == []
assert table.transform(m4) == []

#5 Проверка диагонального узора (размер 3)
expected_pattern = [
    [0, 1, 1],
    [2, 0, 1],
    [2, 2, 0]]
assert table.diagonal_pattern(3) == expected_pattern, "Ошибка в diagonal_pattern"

#6 Проверка индивидуального варианта 2 (контрольная матрица)
control_matrix = [[-2, 0, 3], [4, -5, 6]]
expected_transformed = [[-2, 0, 1], [1, -5, 1]]
assert table.transform(control_matrix) == expected_transformed, "Ошибка в transform для варианта 2"

#7 Проверка, что исходная матрица не изменилась после transform
result = table.transform(control_matrix)
result[0][0] = 999
assert control_matrix[0][0] == -2, "Исходная матрица была изменена!"

print("Все тесты пройдены успешно!")
