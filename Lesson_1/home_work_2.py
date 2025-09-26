# Завдання 2
# Напишіть декоратор, який буде заміряти час виконання для наданої функції.

import time
from operator import mul


def time_counter(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()

        print(
            f"{end_time - start_time} seconds have passed since the function {func.__name__} was started."
        )

        return result

    return wrapper


@time_counter
def sum_f(number: int) -> None:
    print(f"Result sum_f({number}) is: ", sum(list(range(number))))


@time_counter
def mul_f(num_1: int, num_2: int) -> None:
    print(f"Result mul_f({num_1}, {num_2}) is: ", mul(num_1, num_2))


if __name__ == "__main__":
    sum_f(100000)
    mul_f(500, 11)
