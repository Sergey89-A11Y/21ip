def calculate_distance(x1, y1, x2, y2):
    """
    Считает расстояние между двумя точками.

    Args:
        x1, y1 (float): Координаты первой точки.
        x2, y2 (float): Координаты второй точки.

    Returns:
        float: Расстояние.
    """
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

def calculate_triangle_S(a, b, c):
    """
    Считает площадь треугольника по трем сторонам.

    Args:
        a, b, c (float): Стороны треугольника.

    Returns:
        float: Площадь треугольника.
    """
    p = (a + b + c) / 2
    return (p * (p - a) * (p - b) * (p - c)) ** 0.5

x1, y1 = map(float, input("Введите координаты точки A (x y): ").split())
x2, y2 = map(float, input("Введите координаты точки B (x y): ").split())
x3, y3 = map(float, input("Введите координаты точки C (x y): ").split())

a = calculate_distance(x1, y1, x2, y2)
b = calculate_distance(x2, y2, x3, y3)
c = calculate_distance(x3, y3, x1, y1)

S = calculate_triangle_S(a, b, c)
print(f"Площадь треугольника: {S:.3f}")
