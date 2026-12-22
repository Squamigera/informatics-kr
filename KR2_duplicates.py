def input_list(message):
    """Запрашивает список целых чисел, пока не будет введён корректный"""
    while True:
        user_input = input(message).strip()

        if not user_input:
            print("Ошибка! Список не должен быть пустым.")
            continue

        try:
            # Разбиение строки по пробелам с преобразованием в целые числа
            numbers = [int(item) for item in user_input.split()]
            return numbers
        except ValueError:
            print("Ошибка! Введите только целые числа, разделённые пробелами.")


def find_duplicates(numbers):
    """Возвращает кортеж повторяющихся элементов без дублирования"""
    duplicates = []

    for number in numbers:
        # Элемент повторяется и ещё не добавлен в результат
        if numbers.count(number) > 1 and number not in duplicates:
            duplicates.append(number)

    return tuple(duplicates)


def count_occurrences(numbers, duplicates):
    """Возвращает список кортежей (элемент, количество вхождений)"""
    result = []

    for number in duplicates:
        result.append((number, numbers.count(number)))

    return result


def main():
    numbers = input_list("Введите целые числа через пробел: ")
    duplicates = find_duplicates(numbers)

    print("Исходный список:", numbers)

    if len(duplicates) == 0:
        print("Повторяющихся элементов нет")
    else:
        for number, count in count_occurrences(numbers, duplicates):
            print(f"Элемент {number} встречается {count} раз(а)")

    print("Кортеж повторяющихся значений:", duplicates)


if __name__ == "__main__":
    main()
