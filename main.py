from fibonacci import get_fibonacci
from figur import get_figur

mode = input("Выберите режим (fibonacci или figur): ")

if mode != "fibonacci" and mode != "figur":
    print("Ошибка: нужно ввести fibonacci или figur.")
else:
    num = input("Введите натуральное число n (от 1 до 10000): ")

    if not num.isdigit():
        print("Ошибка: нужно ввести только цифры без букв и символов.")
    else:
        n = int(num)
        if n < 1 or n > 10000:
            print("Ошибка: число должно быть от 1 до 10000.")
        else:
            if mode == "fibonacci":
                print(get_fibonacci(n))
            elif mode == "figur":
                print(get_figur(n))
