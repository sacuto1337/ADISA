MAX_N = 10000

def _validate_n(n: int) -> None:
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Значение n должно быть целым числом.")
    if n < 1:
        raise ValueError("Число n должно быть не меньше 1.")
    if n > MAX_N:
        raise ValueError(f"Число n не должно превышать {MAX_N}.")

def get_dodecagonal(n: int) -> int:
    _validate_n(n)
    return (10 * n**2 - 8 * n) // 2

def get_dodecagonal_sequence(n: int) -> list[int]:
    _validate_n(n)
    return [get_dodecagonal(i) for i in range(1, n + 1)]
