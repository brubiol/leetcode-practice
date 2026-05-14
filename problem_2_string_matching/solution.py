def _parse(s: str) -> list[str]:
    result = []
    i = 0
    while i < len(s):
        if s[i].isdigit():
            j = i
            while j < len(s) and s[j].isdigit():
                j += 1
            result.extend(["?"] * int(s[i:j]))
            i = j
        else:
            result.append(s[i].lower())
            i += 1
    return result


def can_be_identical(S: str, T: str) -> bool:
    arr_s = _parse(S)
    arr_t = _parse(T)

    if len(arr_s) != len(arr_t):
        return False

    for c1, c2 in zip(arr_s, arr_t):
        if c1 != "?" and c2 != "?" and c1 != c2:
            return False

    return True


if __name__ == "__main__":
    cases = [
        ("a10", "10a", True),
        ("A2Le", "2pL1", True),
        ("abc", "abc", True),
        ("abc", "ABC", True),
        ("abc", "xyz", False),
        ("ab", "a2", False),       # lengths 2 vs 3
        ("a1b", "a1c", False),     # a?b vs a?c — position 2 conflict
        ("1a", "a1", True),        # ?a vs a? — compatible
        ("apple", "A2Le", True),   # apple vs a??le — compatible (wait: A2Le = a??le length 5, apple length 5)
        ("", "", True),
        ("1", "a", True),          # ? vs a — OK
        ("a", "b", False),
    ]
    for S, T, expected in cases:
        result = can_be_identical(S, T)
        status = "PASS" if result == expected else "FAIL"
        print(f"[{status}] can_be_identical({S!r}, {T!r}) = {result}  (expected {expected})")
