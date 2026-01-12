"""
Задание 3: Вывод нечётных чисел от A до B в порядке убывания.

Даны два целых числа A и B, где A > B.
Программа выводит все нечётные числа от A до B включительно,
в порядке убывания.
"""


def print_odd_numbers_descending(a: int, b: int) -> None:
    """
    Выводит все нечётные числа от A до B включительно в порядке убывания.
    """
    for number in range(a, b - 1, -1):
        if number % 2 != 0:
            print(number)


if __name__ == "__main__":
    print("Введите два целых числа A и B, где A > B\n")
    while True:
        try:
            a_value = int(input("Введите число A: "))
            b_value = int(input("Введите число B: "))

            if a_value <= b_value:
                raise ValueError("A должно быть больше B")

            print(f"\nНечётные числа от {a_value} до {b_value} в порядке убывания:")
            print_odd_numbers_descending(a_value, b_value)
            break

        except ValueError as e:
            if "A должно быть больше B" in str(e):
                print(f"Ошибка: {e}\n")
            else:
                print("Ошибка: введите целое число\n")
