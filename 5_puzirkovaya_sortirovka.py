import random
from time import perf_counter


def make_data():
    random.seed(42)
    base = [random.randint(0, 9999) for _ in range(5000)]

    data = {
        "A_random": base,
        "B_sorted": sorted(base),
        "C_reverse": sorted(base, reverse=True),
        "D_nearly": None,
        "E_dups": [random.randint(0, 49) for _ in range(5000)],
    }

    nearly = sorted(base)
    for _ in range(50):
        i = random.randint(0, len(nearly) - 2)
        nearly[i], nearly[i + 1] = nearly[i + 1], nearly[i]
    data["D_nearly"] = nearly
    return data

# Обычная пузырьковая сортировка
def bubble_sort(a):
    result = a.copy()
    sravneniya = 0
    swaps = 0

    for i in range(len(result) - 1):
        for j in range(len(result) - 1 - i):
            sravneniya += 1
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swaps += 1

    return result, sravneniya, swaps

# Пузырьковая сортировка с ранним выходом
def bubble_early(a):
    result = a.copy()
    sravneniya = 0
    swaps = 0

    for i in range(len(result) - 1):
        changed = False
        for j in range(len(result) - 1 - i):
            sravneniya += 1
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swaps += 1
                changed = True
        if not changed:
            break

    return result, sravneniya, swaps

# Пузырьковая сортировка с границей последнего обмена
def bubble_last_swap(a):
    result = a.copy()
    sravneniya = 0
    swaps = 0
    right = len(result) - 1

    while right > 0:
        last_swap = 0
        for j in range(right):
            sravneniya += 1
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swaps += 1
                last_swap = j
        right = last_swap

    return result, sravneniya, swaps


def main():
    data = make_data()
    algorithms = [
        ("Base", bubble_sort),
        ("Early exit", bubble_early),
        ("Last swap", bubble_last_swap),
    ]

    print("Проверка правильности сортировки:")
    for name, values in data.items():
        expected = sorted(values)
        ok = all(function(values)[0] == expected for _, function in algorithms)
        print(f"{name}: {'OK' if ok else 'ERROR'}")

    print("Результаты (время в миллисекундах):")
    print(f"{'Набор':<12} {'Версия':<12} {'Сравнения':>12} {'Обмены':>12} {'Время, мс':>12}")
    print("-" * 64)

    for name, values in data.items():
        for label, function in algorithms:
            start = perf_counter()
            result, sravneniya, swaps = function(values)
            elapsed = (perf_counter() - start) * 1000
            print(f"{name:<12} {label:<12} {sravneniya:>12} {swaps:>12} {elapsed:>12.2f}")

    print("Ожидаемое число сравнений базовой версии:")
    print("n * (n - 1) / 2 = 5000 * 4999 / 2 = 12 497 500")


if __name__ == "__main__":
    main()
