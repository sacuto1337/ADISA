import argparse
import sys

from dodecagonal import get_dodecagonal, get_dodecagonal_sequence
from fibonacci import get_fibonacci, get_fibonacci_sequence

MAX_N = 10000

def parse_natural_number(raw_value: str) -> int:
    if not raw_value.isdigit():
        raise argparse.ArgumentTypeError("Введите целое число от 1 до 10000.")
    number = int(raw_value)
    if number < 1 or number > MAX_N:
        raise argparse.ArgumentTypeError("Число должно быть от 1 до 10000.")
    return number

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["fib", "dod"])
    parser.add_argument("n", type=parse_natural_number)
    parser.add_argument("-s", "--seq", action="store_true")
    return parser.parse_args()

def main() -> None:
    args = parse_args()
    try:
        if args.mode == "fib":
            if args.seq:
                result = get_fibonacci_sequence(args.n)
                print(*result, sep=", ")
            else:
                print(get_fibonacci(args.n))
        elif args.mode == "dod":
            if args.seq:
                result = get_dodecagonal_sequence(args.n)
                print(*result, sep=", ")
            else:
                print(get_dodecagonal(args.n))
    except (ValueError, TypeError) as err:
        print(f"Ошибка: {err}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
