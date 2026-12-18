num = int(input("Введите номер кармана (0-36): "))

# Проверяем, что номер входит в диапазон от 0 до 36
if 0 <= num <= 36:
    if num == 0:
        print("зеленый")
    elif 1 <= num <= 10:
        if num % 2 == 1:
            print("красный")
        else:
            print("черный")
    elif 11 <= num <= 18:
        if num % 2 == 1:
            print("черный")
        else:
            print("красный")
    elif 19 <= num <= 28:
        if num % 2 == 1:
            print("красный")
        else:
            print("черный")
    else:
        if num % 2 == 1:
            print("черный")
        else:
            print("красный")
else:
    print("ошибка ввода")
