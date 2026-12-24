import csv
import random
from statistics import median
from time import perf_counter

from datasets import almost_reversed, near_sorted, random_numbers, random_tail, repeated_values
from plots import RESULTS, plot_results
from sorts import insertion_sort, insertion_sort_with_bin_search

SIZES = (100, 500, 1000, 2000, 4000, 6000, 8000, 10000)
CASES = {
    "Случайные числа": random_numbers,
    "Почти обратный порядок": almost_reversed,
    "Повторяющиеся значения": repeated_values,
    "Случайные последние 5%": random_tail,
    "Смещение до 10 позиций": near_sorted,
}


def measure(sort, numbers, expected):
    times = []
    for _ in range(3):
        data = numbers.copy()
        start = perf_counter()
        sort(data)
        times.append((perf_counter() - start) * 1000)
        if data != expected:
            raise ValueError(f"Ошибка сортировки в {sort.__name__}")
    return median(times)


def run():
    random.seed(42)
    RESULTS.mkdir(exist_ok=True)
    with (RESULTS / "times.csv").open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow(["Данные", "n", "Обычная (мс)", "С двоичным поиском (мс)"])
        for name, generate in CASES.items():
            print(name)
            for n in SIZES:
                numbers = generate(n)
                expected = sorted(numbers)
                normal = measure(insertion_sort, numbers, expected)
                binary = measure(insertion_sort_with_bin_search, numbers, expected)
                writer.writerow([name, n, f"{normal:.6f}", f"{binary:.6f}"])
                print(f"{n:5}  {normal:10.4f} мс  {binary:10.4f} мс")


if __name__ == "__main__":
    run()
    plot_results()
