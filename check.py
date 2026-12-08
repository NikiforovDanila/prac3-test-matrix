"""Проверяющая программа (ПР № 3, Вариант Б, N = 19, K = 12)."""

import sys
from time import perf_counter

from service import check

N = 19
K = 8 + N % 5


def report(case, expected, actual):
    status = "PASS" if actual == expected else "FAIL"
    print(case, expected, actual, status, sep=" | ")


def main():
    cases = [
        ([0, 60], "OK"),
        ([30] * K, "OK"),
        (None, "TYPE"),
        ([], "EMPTY"),
        ([30, True], "BAD_ITEM"),
        ([61], "BAD_ITEM"),
        ([-1], "BAD_ITEM"),
        ([None] * (K + 1), "OVERLOAD"),
    ]
    for i, (values, expected) in enumerate(cases, 1):
        report(f"Б-{i:02}", expected, check(values, K))

    # Б-09 / Б5: стресс-сценарий 1000 * K отсчётов, затем одиночный [30]
    actual_09 = (check([30] * (1000 * K), K), check([30], K))
    report("Б-09", ("OVERLOAD", "OK"), actual_09)

    # Б-10 / Б5 (Раздел 7, испытание 2): восстановление ровно K допустимыми отсчётами
    t0 = perf_counter()
    actual_10 = (check([30] * (1000 * K), K), check([30] * K, K))
    elapsed_ms = (perf_counter() - t0) * 1000.0
    report("Б-10", ("OVERLOAD", "OK"), actual_10)

    if "--timing" in sys.argv:
        print(f"Длительность прогона Б-10 (N={N}, K={K}, 1000*K={1000 * K}): {elapsed_ms:.4f} мс", file=sys.stderr)


if __name__ == "__main__":
    main()
