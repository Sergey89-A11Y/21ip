TAX_RATE = 0.13

income = float(input("Введите годовой доход: "))

tax = income * TAX_RATE
net_income = income - tax

print(f"Общая сумма дохода: {income}")
print(f"Сумма рассчитанного налога: {tax}")
print(f"Сумма на руки: {net_income}")
