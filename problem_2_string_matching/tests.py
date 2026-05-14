import sys

try:
    from starter import can_be_identical
    _source = "starter.py"
except (ImportError, TypeError):
    from solution import can_be_identical
    _source = "solution.py"

print(f"Running tests against: {_source}\n")


def test(S, T, expected, label=""):
    result = can_be_identical(S, T)
    status = "PASS" if result == expected else "FAIL"
    tag = f" ({label})" if label else ""
    print(f"[{status}]{tag}  can_be_identical({S!r}, {T!r}) = {result}  (expected {expected})")
    return result == expected


passed = 0
cases = [
    # --- Provided examples ---
    ("a10",  "10a",   True,  "a + 10 unknowns vs 10 unknowns + a, both len 11"),
    ("A2Le", "2pL1",  True,  "candidate 1 example; case-insensitive"),

    # --- Original string can be recovered ---
    ("apple","A2Le",  True,  "apple vs a??le, both len 5"),

    # --- Exact matches ---
    ("abc",  "abc",   True,  "identical strings"),
    ("abc",  "ABC",   True,  "case insensitive — same after lowercasing"),
    ("abc",  "xyz",   False, "all letters conflict at position 0"),
    ("a",    "b",     False, "single char mismatch"),
    ("a",    "a",     True,  "single char match"),

    # --- Length mismatches (expanded, not raw) ---
    ("ab",   "a2",    False, "ab len 2, a?? len 3 -> False"),
    ("abc",  "a3",    False, "abc len 3, a??? len 4 -> False"),
    ("abc",  "a2",    True,  "abc len 3, a?? len 3, a=a b=? c=? -> True"),

    # --- Unknown interactions ---
    ("1",    "a",     True,  "? vs a -> compatible"),
    ("1",    "1",     True,  "? vs ? -> compatible"),
    ("a1b",  "a1c",   False, "a?b vs a?c — position 2: b != c"),
    ("1a",   "a1",    True,  "?a vs a? -> both compatible"),
    ("2a",   "a2",    True,  "??a vs a?? len 3: all positions compatible"),

    # --- KEY edge case: multi-digit numbers ---
    ("a10",  "a10",   True,  "same encoding"),
    ("10a",  "5a5",   True,  "both len 11: pos 5 ?=a, pos 10 a=? -> True"),
    ("1a",   "10",    False, "?a len 2, ??????????  len 10 -> different lengths"),

    # --- Empty ---
    ("",     "",      True,  "both empty"),
    ("1",    "",      False, "? len 1 vs empty len 0 -> False"),
]

total = len(cases)
for args in cases:
    if test(*args):
        passed += 1

print(f"\n{passed}/{total} tests passed")
if passed < total:
    sys.exit(1)
