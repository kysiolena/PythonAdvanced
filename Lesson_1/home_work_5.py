# Завдання 5
#
# Створіть список цілих чисел.
# Отримайте список квадратів непарних чисел із цього списку.

if __name__ == "__main__":
    numbers = list(range(-10, 10))
    odd_numbers = [n for n in numbers if n % 2]
    # odd_numbers = list(filter(lambda n: n % 2, numbers))
    square_numbers = list(map(lambda n: n**2, odd_numbers))

    print(numbers)
    print(odd_numbers)
    print(square_numbers)
