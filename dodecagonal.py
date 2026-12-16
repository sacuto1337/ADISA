"""Модуль для вычисления 12-угольных (додекагональных) фигурных чисел."""

MAX_N = 10_000


def _validate_n(n: int) -> None:
    """Проверяет, что n — целое число от 1 до 10 000."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Значение n должно быть целым числом.")
    if n < 1:
        raise ValueError("Номер элемента n должен быть натуральным числом (n >= 1).")
    if n > MAX_N:
        raise ValueError(f"Значение n не должно превышать {MAX_N}.")


def get_dodecagonal(n: int) -> int:
    """
    Возвращает n-е 12-угольное число по формуле:
    D_n = 1/2 * (10 * n^2 - 8 * n) = 5 * n^2 - 4 * n.
    Последовательность: 1, 12, 33, 64, 105, 156, 217, 288, 369, 460...
    """
    _validate_n(n)

    return (10 * n**2 - 8 * n) // 2


def get_dodecagonal_sequence(n: int) -> list[int]:
    """Возвращает список первых n 12-угольных фигурных чисел."""
    _validate_n(n)

    return [get_dodecagonal(i) for i in range(1, n + 1)]
