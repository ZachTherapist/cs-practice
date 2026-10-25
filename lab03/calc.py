"""Простой калькулятор для лабораторной работы 3."""


def add(a, b):
    """Вернуть сумму двух чисел."""
    return a + b


def subtract(a, b):
    """Вернуть разность двух чисел."""
    return a - b


def multiply(a, b):
    """Вернуть произведение двух чисел."""
    return a * b


def divide(a, b):
    """Вернуть частное двух чисел или None при делении на ноль."""
    if b == 0:
        return None
    return a / b


def main():
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    print(f"{a} + {b} = {add(a, b)}")
    print(f"{a} - {b} = {subtract(a, b)}")
    print(f"{a} * {b} = {multiply(a, b)}")
    result = divide(a, b)
    if result is None:
        print("Деление на ноль невозможно")
    else:
        print(f"{a} / {b} = {result}")


if __name__ == "__main__":
    main()
