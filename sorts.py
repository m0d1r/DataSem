def insertion_sort(some_list, steps=None):
    for i in range(1, len(some_list)):
        j = i
        while j > 0 and some_list[j - 1] > some_list[j]:
            some_list[j - 1], some_list[j] = some_list[j], some_list[j - 1]
            j -= 1

        if steps is not None:
            swaps = i - j
            comparisons = swaps + int(j > 0)
            steps.append((some_list.copy(), comparisons, swaps))
    return some_list


def insertion_sort_with_bin_search(some_list):
    for i in range(1, len(some_list)):
        left, right = 0, i
        while left < right:
            mid = (left + right) // 2
            if some_list[mid] > some_list[i]:
                right = mid
            else:
                left = mid + 1

        for j in range(i, left, -1):
            some_list[j - 1], some_list[j] = some_list[j], some_list[j - 1]
    return some_list
