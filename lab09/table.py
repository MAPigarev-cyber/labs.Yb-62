

def row_sums(matrix):
    """Возвращает список сумм строк."""
    if not matrix:
        return []
    return [sum(row) for row in matrix]

def column_sums(matrix):
    """Возвращает список сумм столбцов."""
    if not matrix:
        return []
    
    cols = len(matrix[0])
    return [sum(matrix[row][col] for row in range(len(matrix))) for col in range(cols)]

def diagonal_pattern(size):
    
    if size < 1:
        return []
    
    matrix = []
    for r in range(size):
        row = []
        for c in range(size):
            if r == c:
                row.append(0)
            elif r < c:
                row.append(1)
            else:
                row.append(2)
        matrix.append(row)
    return matrix

def transform(matrix):
    
#Индивидуальный вариант 2: Положительные заменить единицами.
    
    if not matrix:
        return []
    
    new_matrix = []
    for row in matrix:
        new_row = []
        for item in row:
            if item > 0:
                new_row.append(1)
            else:
                new_row.append(item)
        new_matrix.append(new_row)
    return new_matrix
