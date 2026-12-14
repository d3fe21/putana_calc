"""Консольный калькулятор.

Операции: сложение, вычитание, умножение, деление,
среднее арифметическое списка чисел.
Запуск: python main.py  (или python3 main.py)
"""


def add(a, b):
    """Сложение двух чисел."""
    return a + b


def subtract(a, b):
    """Вычитание: a - b."""
    return a - b


def multiply(a, b):
    """Умножение двух чисел."""
    return a * b


def divide(a, b):
    """Деление a на b. При b == 0 выбрасывает ValueError."""
    if b == 0:
        raise ValueError("Деление на ноль невозможно.")
    return a / b


def average(numbers):
    """Среднее арифметическое списка. Для пустого списка — ValueError."""
    if not numbers:
        raise ValueError("Список чисел пуст.")
    return sum(numbers) / len(numbers)


def parse_number(text):
    """Преобразует строку в число (допускается запятая как разделитель).

    При некорректном вводе выбрасывает ValueError.
    """
    cleaned = text.strip().replace(",", ".")
    try:
        value = float(cleaned)
    except ValueError:
        raise ValueError(f"Некорректное число: «{text.strip()}».") from None
    if value != value or value in (float("inf"), float("-inf")):
        raise ValueError(f"Некорректное число: «{text.strip()}».")
    return value


def parse_numbers(text):
    """Разбирает строку с числами, разделёнными пробелами."""
    parts = text.split()
    if not parts:
        raise ValueError("Список чисел пуст.")
    return [parse_number(part) for part in parts]


def format_result(value):
    """Красивый вывод: 5.0 -> 5, 2.5 -> 2.5."""
    if value == int(value):
        return str(int(value))
    return str(round(value, 10))


BINARY_OPERATIONS = {
    "1": ("Сложение", add),
    "2": ("Вычитание", subtract),
    "3": ("Умножение", multiply),
    "4": ("Деление", divide),
}

MENU = """
=== Калькулятор-сеньор ===
1. Сложение
2. Вычитание
3. Умножение
4. Деление
5. Среднее арифметическое списка
0. Выход"""


def run_binary(choice):
    """Запрашивает два числа и выполняет выбранную операцию."""
    name, func = BINARY_OPERATIONS[choice]
    a = parse_number(input("Первое число: "))
    b = parse_number(input("Второе число: "))
    print(f"{name}: {format_result(func(a, b))}")


def run_average():
    """Запрашивает список чисел и выводит среднее."""
    numbers = parse_numbers(input("Числа через пробел: "))
    print(f"Среднее: {format_result(average(numbers))}")


def main():
    """Главный цикл меню."""
    while True:
        print(MENU)
        choice = input("Выберите пункт: ").strip()
        if choice == "0":
            print("До свидания!")
            break
        try:
            if choice in BINARY_OPERATIONS:
                run_binary(choice)
            elif choice == "5":
                run_average()
            else:
                print("Ошибка: неверный пункт меню 0_0.")
        except ValueError as error:
            print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
