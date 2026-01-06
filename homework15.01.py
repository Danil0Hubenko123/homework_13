import pulp

# Обираємо LpMaximize, оскільки нам потрібно максимізувати виробництво
model = pulp.LpProblem("Maximize_Production", pulp.LpMaximize)

# Використовуємо Integer, оскільки зазвичай напої рахуються цілими одиницями (або Continuous для літрів)
lemonade = pulp.LpVariable('Lemonade', lowBound=0, cat='Integer')
fruit_juice = pulp.LpVariable('Fruit_Juice', lowBound=0, cat='Integer')

model += lemonade + fruit_juice, "Total_Production"

model += 2 * lemonade + 1 * fruit_juice <= 100, "Water_Limit"
model += 1 * lemonade <= 50, "Sugar_Limit"
model += 1 * lemonade <= 30, "Lemon_Juice_Limit"
model += 2 * fruit_juice <= 40, "Fruit_Puree_Limit"

model.solve()

# Вивід результатів
print(f"Статус рішення: {pulp.LpStatus[model.status]}")
print(f"Виробити Лимонаду: {lemonade.varValue} од.")
print(f"Виробити Фруктового соку: {fruit_juice.varValue} од.")
print(f"Загальна кількість продуктів: {pulp.value(model.objective)} од.")

