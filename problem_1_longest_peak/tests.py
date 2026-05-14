import sys
import os

# Try importing from starter first; fall back to solution
try:
    from starter import longest_peak
    _source = "starter.py"
except (ImportError, TypeError):
    from solution import longest_peak
    _source = "solution.py"

print(f"Running tests against: {_source}\n")


def test(A, expected, label=""):
    result = longest_peak(A)
    status = "PASS" if result == expected else "FAIL"
    tag = f" ({label})" if label else ""
    print(f"[{status}]{tag}  longest_peak({A}) = {result}  (expected {expected})")
    return result == expected


passed = 0
total = 0

# --- Provided examples ---
cases = [
    ([1, 3, 5, 4, 2],         5,  "full mountain, all unique"),
    ([1, 2],                   2,  "ascending only"),
    ([2, 3, 3, 2, 2, 2, 1],   4,  "duplicates on one value"),
    ([1, 2, 3, 4, 4, 5],      6,  "4 appears twice — both sides"),

    # --- Edge cases ---
    ([],                       0,  "empty array"),
    ([42],                     1,  "single element"),
    ([5, 5, 5],                1,  "all same — only tip"),
    ([1, 1, 2, 2],             3,  "two pairs: tip=2(×2→1), 1(×2→2) => 3"),
    ([1, 2, 2, 3],             4,  "2 appears twice: 1,2,3,2"),
    ([3, 3, 3, 3],             1,  "all duplicates of one value"),
    ([1, 1, 1, 2, 2, 2, 3, 3, 3], 5, "three values all duplicated: 1+2+2 = 5 (tip=3 contributes 1, 2→2, 1→2)"),
]

for args in cases:
    total += 1
    if test(*args):
        passed += 1

print(f"\n{passed}/{total} tests passed")
if passed < total:
    sys.exit(1)
