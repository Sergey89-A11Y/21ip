USD_TO_RUB = 95.50

def convert_usd_to_rub(ammount_usd):
    """
    Переводит доллары в рубли.

    Args:
        amount_usd (float): Сумма в долларах.

    Returns:
        float: Сумма в рублях.
    """
    return ammount_usd * USD_TO_RUB
usd = float(input("Введите сумму в доларах: "))
rub = convert_usd_to_rub(usd)
print(f"Сумма в руб.: {rub}")