# Завдання 3
#
# Напишіть програму яка буде виводити 25 перших чисел Фібоначі,
# використовуючи для цього три наведені в тексті заняття функції —
# без кешу,
# з кешем довільної довжини,
# з кешем з модулю functools з максимальною кількістю 10 елементів
# та з кешем з модулю functools з максимальною кількістю 16 елементів.

from functools import lru_cache, cache

from home_work_2 import time_counter


def fib(n: int) -> None:
    """Write Fibonacci series up to n."""
    a, b = (0, 1)

    for _ in range(n):
        print(a, end=" ")
        a, b = (b, a + b)

    print()


@time_counter
def fib_no_cache(n: int) -> None:
    fib(n)


@time_counter
@cache
def fib_cache(n: int) -> None:
    fib(n)


@time_counter
@lru_cache(maxsize=10)
def fib_cache_10(n: int) -> None:
    fib(n)


@time_counter
@lru_cache(maxsize=16)
def fib_cache_16(n: int) -> None:
    fib(n)


if __name__ == "__main__":
    fib_no_cache(25)
    fib_cache(25)
    fib_cache_10(25)
    fib_cache_16(25)
