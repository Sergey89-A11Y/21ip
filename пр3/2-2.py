mytuple = (1, 2, 3)
print("Исходный :", mytuple)
try:
    mytuple[0] = 100
except TypeError as error:
    print("Ошибка при изменении :", error)