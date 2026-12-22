""" Метод рассчитывает начисленные проценты и итоговую сумму вклада по простым
процентам, при некорректных данных возвращает None """
def calculate_deposit(amount, rate, years):
    # Проверка: сумма и срок положительные, ставка неотрицательная
    if amount <= 0 or rate < 0 or years <= 0:
        return None

    interest = amount * rate / 100 * years  # Начисленные проценты
    total = amount + interest  # Итоговая сумма вклада
    return round(interest, 2), round(total, 2)


""" Метод запрашивает данные вклада и выводит результат расчёта """
def main():
    try:
        amount = float(input("Введите сумму вклада (руб.): "))
        rate = float(input("Введите годовую ставку (%): "))
        years = int(input("Введите количество лет: "))
    except ValueError:
        # Введено не число
        print("Ошибка: необходимо ввести числа")
        return

    result = calculate_deposit(amount, rate, years)

    if result is None:
        print("Ошибка: сумма и срок вклада должны быть положительными, ставка не может быть отрицательной")
        return

    interest, total = result
    print(f"Исходная сумма: {amount:.2f} руб.")
    print(f"Начисленные проценты: {interest:.2f} руб.")
    print(f"Итоговая сумма: {total:.2f} руб.")


if __name__ == "__main__":
    main()
