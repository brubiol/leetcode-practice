def can_be_identical(S: str, T: str) -> bool:
    """
    Given two encoded strings S and T where digits represent missing characters,
    return True if S and T could represent the same original string.

    Encoding: letters are literal; a digit sequence like "10" means 10 unknown chars.
    Comparison is case-insensitive.

    Examples:
        can_be_identical("a10", "10a")   -> True
        can_be_identical("A2Le", "2pL1") -> True
        can_be_identical("abc", "xyz")   -> False
        can_be_identical("ab", "a2")     -> False  (lengths: 2 vs 3)
    """
    pass
