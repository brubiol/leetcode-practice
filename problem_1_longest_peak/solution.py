from collections import Counter


def longest_peak(A: list[int]) -> int:
    if not A:
        return 0

    freq = Counter(A)
    unique_vals = sorted(freq.keys())

    # The peak tip is always the maximum unique value — used exactly once
    # even if it appears multiple times in the input.
    # Every other unique value can appear on BOTH the ascending and descending
    # sides if its frequency >= 2, otherwise it can only be on one side.
    total = 1  # tip
    for v in unique_vals[:-1]:
        total += min(freq[v], 2)

    return total


if __name__ == "__main__":
    cases = [
        ([1, 3, 5, 4, 2], 5),
        ([1, 2], 2),
        ([2, 3, 3, 2, 2, 2, 1], 4),
        ([1, 2, 3, 4, 4, 5], 6),
        ([], 0),
        ([7], 1),
        ([5, 5, 5], 1),
        ([1, 1, 2, 2], 3),  # tip=2(×2→contributes 1), 1(×2→contributes 2) = 3
    ]
    for A, expected in cases:
        result = longest_peak(A)
        status = "PASS" if result == expected else "FAIL"
        print(f"[{status}] longest_peak({A}) = {result}  (expected {expected})")
