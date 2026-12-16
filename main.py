"""Главный модуль программы с интерфейсом командной строки (CLI)."""

import argparse
import sys

from dodecagonal import get_dodecagonal, get_dodecagonal_sequence
from fibonacci import get_fibonacci, get_fibonacci_sequence

MAX_N = 10_000


def parse_natural_number(raw_value: str) -> int:
    """
    Проверяет, что введена строка только из цифр, представляющая
    натуральное число от 1 до 10 000.
    """
    if not raw_value.isdigit():
        raise argparse.ArgumentTypeError(
            f"Некорректный ввод '{raw_value}'. Разрешены только натуральные числа без букв, знаков и символов (от 1 до {MAX_N})."
        )

    number = int(raw_value)
    if number < 1 or number > MAX_N:
        raise argparse.ArgumentTypeError(
            f"Число {number} вне допустимого диапазона. Введите число от 1 до {MAX_N}."
        )

    return number


def parse_args() -> argparse.Namespace:
    """Разбор аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="Вычисление чисел Фибоначчи и 12-угольных фигурных чисел."
    )
    parser.add_argument(
        "mode",
        choices=["fib", "dod"],
        help="Тип последовательности: 'fib' — числа Фибоначчи, 'dod' — 12-угольные числа.",
    )
    parser.add_argument(
        "n",
        type=parse_natural_number,
        help=f"Натуральное число n от 1 до {MAX_N}.",
    )
    parser.add_argument(
        "-s",
        "--seq",
        action="store_true",
        help="Вывести всю последовательность первых n чисел вместо одного значения.",
    )
    return parser.parse_args()


def main() -> None:
    """Точка входа в программу."""
    args = parse_args()

    try:
        if args.mode == "fib":
            if args.seq:
                result = get_fibonacci_sequence(args.n)
                print(f"Первые {args.n} чисел Фибоначчи: {', '.join(map(str, result))}")
            else:
                result = get_fibonacci(args.n)
                print(f"{args.n}-е число Фибоначчи: {result}")

        elif args.mode == "dod":
            if args.seq:
                result = get_dodecagonal_sequence(args.n)
                print(f"Первые {args.n} 12-угольных чисел: {', '.join(map(str, result))}")
            else:
                result = get_dodecagonal(args.n)
                print(f"{args.n}-е 12-угольное число: {result}")

    except (ValueError, TypeError) as err:
        print(f"Ошибка ввода: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
