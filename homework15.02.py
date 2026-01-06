import numpy as np

# Параметри
n_points = 100000  # Кількість випадкових точок
a = 0
b = 2
y_max = 4

# Генеруємо випадкові координати x та y
x_rand = np.random.uniform(a, b, n_points)
y_rand = np.random.uniform(0, y_max, n_points)

# Перевіряємо, які точки знаходяться під кривою f(x) = x^2
under_curve = y_rand < (x_rand**2)
points_under = np.sum(under_curve)

# Обчислюємо площу
mc_result = (points_under / n_points) * (b - a) * y_max

print(f"Результат методу Монте-Карло ({n_points} точок): {mc_result}")

