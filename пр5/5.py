B5000 = 5000
B2000 = 2000
B1000 = 1000
B500 = 500
B200 = 200
B100 = 100

money = int(input("Введите сумму для снятия: "))

c5000 = money // B5000
money = money % B5000

c2000 = money // B2000
money = money % B2000

c1000 = money // B1000
money = money % B1000

c500 = money // B500
money = money % B500

c200 = money // B200
money = money % B200

c100 = money // B100

print(f"Купюр по 5000: {c5000}")
print(f"Купюр по 2000: {c2000}")
print(f"Купюр по 1000: {c1000}")
print(f"Купюр по 500: {c500}")
print(f"Купюр по 200: {c200}")
print(f"Купюр по 100: {c100}")