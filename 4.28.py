# === ЗАДАНИЕ 4: Бинарный поиск ===

import time
import random

def binary_search(arr, target):
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


if __name__ == "__main__":
    arr = sorted(random.sample(range(1_000_000), 100_000))
    target = arr[50000]

    start = time.time()
    pos = binary_search(arr, target)
    end = time.time()

    print("=== Пример бинарного поиска ===")
    print("Искомое число:", target)
    print("Позиция:", pos)
    print("Время выполнения:", end - start, "сек")
