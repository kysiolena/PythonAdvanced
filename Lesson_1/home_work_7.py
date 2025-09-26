# Завдання 7
# Створіть звичайну функцію множення двох чисел.
# Створіть карированну функцію множення двох чисел.
# Частково застосуйте її до одного аргументу, до двох аргументiв.
from typing import Callable


def multiply(a: int | float, b: int | float) -> int | float:
    return a * b


def multiply_curried(a: int | float) -> Callable:
    def do_multiply(b: int | float) -> int | float:
        return a * b

    return do_multiply


if __name__ == "__main__":
    print(f"{multiply(11, 3)=}")
    print(f"{multiply_curried(7)(2)=}")

    multiply_to_eight = multiply_curried(8)

    print(f"{multiply_to_eight(10)=}")
