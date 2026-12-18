PI = 3.14

def calculate_rectangle_S(width, height):
    """
    Считает площадь прямоугольника.

    Args:
        width (float): Ширина.
        height (float): Высота.

    Returns:
        float: Площадь прямоугольника.
    """
    return width * height

def calculate_circle_S(radius):
    """
    Считает площадь круга.

    Args:
        radius (float): Радиус.

    Returns:
        float: Площадь круга.
    """
    return PI * radius * radius

width, height = map(float, input("Введите ширину и высоту прямоугольника через пробел: ").split())
rect_S = calculate_rectangle_S(width, height)
print(f"Площадь прямоугольника: {rect_S}")

radius = float(input("Введите радиус круга: "))
circle_S = calculate_circle_S(radius)
print(f"Площадь круга: {circle_S}")
