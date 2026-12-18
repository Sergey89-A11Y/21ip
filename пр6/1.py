TEMP_MIN = 35.0
TEMP_MAX = 38.0
DAV_MIN = 105
DAV_MAX = 140
PULSE_MIN = 55
PULSE_MAX = 110

temp = float(input("Введите температуру: "))
DAV = int(input("Введите давление: "))
pulse = int(input("Введите пульс: "))

# Проверка на адекватность ввода
if not (30 <= temp <= 45 and 40 <= DAV <= 300 and 20 <= pulse <= 250):
    status = "Ошибка ввода"
# Критические отклонения
elif temp < TEMP_MIN or temp > TEMP_MAX:
    status = "Требуется врач"
elif DAV < DAV_MIN or DAV > DAV_MAX:
    status = "Требуется врач"
elif pulse < PULSE_MIN or pulse > PULSE_MAX:
    status = "Требуется врач"
# Нормальные показатели
elif 36.0 <= temp <= 37.0 and 110 <= DAV <= 130 and 60 <= pulse <= 100:
    status = "Нормальное состояние"
# Все остальные случаи
else:
    status = "Легкое недомогание"

print(f"Результат: {status}")