import random


def random_numbers(n):
    return [random.randrange(n) for _ in range(n)]


def almost_reversed(n):
    numbers = list(range(n - 1, -1, -1))
    if n > 1:
        numbers[n // 2] = n
    return numbers


def repeated_values(n):
    numbers = []
    value = 0
    while n:
        count = (n + 1) // 2
        numbers.extend([value] * count)
        n -= count
        value += 1
    random.shuffle(numbers)
    return numbers


def random_tail(n):
    split = n * 95 // 100
    return list(range(split)) + [random.randrange(n) for _ in range(n - split)]


def near_sorted(n):
    numbers = list(range(n))
    for start in range(0, n, 11):
        block = numbers[start:start + 11]
        random.shuffle(block)
        numbers[start:start + 11] = block
    return numbers
