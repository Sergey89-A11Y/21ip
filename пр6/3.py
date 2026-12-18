MIN_POS = 1
MAX_POS = 8

x1, y1 = map(int, input("Введите координаты 1-й клетки (x1 y1) через пробел: ").split())
x2, y2 = map(int, input("Введите координаты 2-й клетки (x2 y2) через пробел: ").split())

if MIN_POS <= x1 <= MAX_POS and MIN_POS <= y1 <= MAX_POS and MIN_POS <= x2 <= MAX_POS and MIN_POS <= y2 <= MAX_POS:
    if (x1 + y1) % 2 == (x2 + y2) % 2:
        print("YES")
    else:
        print("NO")
else:
    print("Ошибка ввода")