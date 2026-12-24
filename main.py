from sorts import insertion_sort


def show_steps(numbers):
    print("Исходный список", numbers)
    steps = []
    insertion_sort(numbers, steps)
    total_comparisons = total_swaps = 0
    print("Шаг  Список                       Сравнения  Перестановки")
    for i, (state, comparisons, swaps) in enumerate(steps, 1):
        print(f"{i:3}  {state}  {comparisons:5}  {swaps:11}")
        total_comparisons += comparisons
        total_swaps += swaps
    print(f"Всего сравнений {total_comparisons}, перестановок {total_swaps}\n")


if __name__ == "__main__":
    show_steps([7, 3, 9, 4, 2, 5, 6, 1, 8])
    show_steps([3, 5, 2, 9, 8, 1, 6, 4, 7])
