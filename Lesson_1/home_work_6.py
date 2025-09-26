# Завдання 6
# Створіть функцію-генератор чисел Фібоначчі.
# Застосуйте до неї декоратор, який залишатиме в послідовності лише парні числа.
from typing import Literal


def only_numbers(mode: Literal["even", "odd"]):
    def decorator(func):
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)

            return [
                n
                for n in result
                if (mode == "even" and not n % 2) or (mode == "odd" and n % 2)
            ]

        return wrapper

    return decorator


def fib(n: int) -> list[int]:
    """Write Fibonacci series up to n."""
    result = []

    a, b = (0, 1)

    for _ in range(n):
        result.append(a)
        a, b = (b, a + b)

    return result


@only_numbers("even")
def fib_even(n: int) -> list[int]:
    return fib(n)


@only_numbers("odd")
def fib_odd(n: int) -> list[int]:
    return fib(n)


if __name__ == "__main__":
    print(f"{fib(15)=}")
    print(f"{fib_even(15)=}")
    print(f"{fib_odd(15)=}")
