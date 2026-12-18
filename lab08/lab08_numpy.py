import numpy as np

# Задание 1. Создание векторов и матриц
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("=== Задание 1 ===")
print("hours:", hours)
print("hours.shape:", hours.shape)
print("hours.ndim:", hours.ndim)
print("hours.size:", hours.size)
print("hours.dtype:", hours.dtype)
print("line:", line)
print("zeros:", zeros)
print("unknown_table:")
print(unknown_table)
print("identity:")
print(identity)

# Задание 2. Индексы и срезы в векторе
print("\n=== Задание 2 ===")
print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2-5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("В обратном порядке:", hours[::-1])

# Задание 3. Строки и столбцы таблицы
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("\n=== Задание 3 ===")
print("shape:", temperatures.shape)
print("ndim:", temperatures.ndim)
print("size:", temperatures.size)
print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:")
print(temperatures[:2, 1:])
print("Центральный фрагмент 2x2:")
print(temperatures[:2, 1:3])

# Задание 4. Прямоугольные срезы
matrix = np.arange(1, 26).reshape(5, 5)

print("\n=== Задание 4 ===")
first_three_rows = matrix[:3, :]
print("Первые три строки:")
print(first_three_rows)
print("shape:", first_three_rows.shape)

last_two_rows = matrix[3:, :]
print("Последние две строки:")
print(last_two_rows)
print("shape:", last_two_rows.shape)

first_two_cols = matrix[:, :2]
print("Первые два столбца:")
print(first_two_cols)
print("shape:", first_two_cols.shape)

fragment = matrix[1:4, 2:5]
print("Фрагмент (строки 1-3, столбцы 2-4):")
print(fragment)
print("shape:", fragment.shape)

corner = matrix[3:, 3:]
print("Правый нижний угол 2x2:")
print(corner)
print("shape:", corner.shape)

# Задание 5. Изменение массива с помощью срезов
print("\n=== Задание 5: примеры ===")
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0
print("vector после vector[1:4] = 0:", vector)

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9
print("small_matrix после срезов:")
print(small_matrix)

print("\n=== Задание 5: changed_hours ===")
changed_hours = hours.copy()
# .copy() нужен, чтобы изменения не затронули исходный массив hours:
# срез присваивает значения в те же данные, поэтому без копии исходный hours тоже бы изменился.
changed_hours[2:5] = 99
changed_hours[::2] = -1
print("changed_hours:", changed_hours)
print("hours (исходный):", hours)

print("\n=== Задание 5: changed_matrix ===")
changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100
print("changed_matrix:")
print(changed_matrix)
print("matrix (исходная):")
print(matrix)

# Задание 6. Изменение формы
print("\n=== Задание 6 ===")
numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print("numbers.shape:", numbers.shape)
print("table.shape:", table.shape)
print("transposed.shape:", transposed.shape)
print("table:")
print(table)
print("transposed:")
print(transposed)

# reshape(3, 4) работает, потому что 3 * 4 == 12, и это совпадает с числом элементов массива.
# reshape(5, 3) вызовет ошибку, потому что 5 * 3 == 15, а в массиве всего 12 элементов.
