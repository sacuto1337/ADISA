"""Модуль для вычисления чисел Фибоначчи."""

MAX_N = 10_000


def _validate_n(n: int) -> None:
    """Проверяет, что n — целое число от 1 до 10 000."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Значение n должно быть целым числом.")
    if n < 1:
        raise ValueError("Номер элемента n должен быть натуральным числом (n >= 1).")
    if n > MAX_N:
        raise ValueError(f"Значение n не должно превышать {MAX_N}.")


def get_fibonacci(n: int) -> int:
    """Возвращает n-е число Фибоначчи (нумерация с 1: 1, 1, 2, 3, 5...)."""
    _validate_n(n)

    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return a


def get_fibonacci_sequence(n: int) -> list[int]:
    """Возвращает список первых n чисел Фибоначчи."""
    _validate_n(n)

    sequence = []
    a, b = 1, 1
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence
