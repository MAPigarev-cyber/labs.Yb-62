import table

def main():
    print("--- Ввод матрицы ---")
    rows = int(input("Количество строк: "))
    columns = int(input("Количество столбцов: "))
    
    matrix = []
    for i in range(rows):
        while True:
            
            line = input(f"Строка {i+1} (нужно {columns} чисел): ").split()
            
            row = [int(x) for x in line]
            
            if len(row) == columns:
                matrix.append(row)
                break
            else:
                print(f"Ошибка: нужно ровно {columns} чисел. Попробуйте снова.")

    print("\nИсходная матрица:")
    for row in matrix:
        print(row)

    print("\n--- Результаты обязательных заданий ---")
    print(f"Суммы строк: {table.row_sums(matrix)}")
    print(f"Суммы столбцов: {table.column_sums(matrix)}")

    
    size = int(input("\nВведите положительный размер для диагонального узора: "))
    print(f"Узор размера {size}:")
    pattern = table.diagonal_pattern(size)
    for row in pattern:
        print(row)

    print("\n--- Индивидуальный вариант 2 ---")
    transformed_matrix = table.transform(matrix)
    print("Преобразованная матрица (положительные -> 1):")
    for row in transformed_matrix:
        print(row)
        
    
    print("\nПроверка: исходная матрица осталась прежней:")
    for row in matrix:
        print(row)

if __name__ == "__main__":
    main()
