# Codility Interview Practice

Practice repo for two Codility coding challenges.

## Problems

| # | Problem | Difficulty |
|---|---------|------------|
| 1 | [Longest Peak](problem_1_longest_peak/) | Medium |
| 2 | [String Matching with Missing Characters](problem_2_string_matching/) | Medium-Hard |

## How to Use

Each problem folder contains:
- `problem.md` — full problem description and examples
- `starter.py` — blank function to fill in yourself
- `solution.py` — complete working solution with explanation
- `tests.py` — test cases to validate your solution

### Run tests against your starter solution
```bash
python problem_1_longest_peak/tests.py
python problem_2_string_matching/tests.py
```

### Run tests against the reference solution
```bash
python -m pytest problem_1_longest_peak/tests.py
python -m pytest problem_2_string_matching/tests.py
```

## Key Tips (from past candidates)

- You only need to **return a count/boolean**, not reconstruct the actual string or array
- Read the problem statement carefully — both questions are easy to misinterpret
- For Problem 2, print/log the parsed representation of each string to debug edge cases
- Multi-digit numbers (e.g. `"a10"`) represent 10 missing characters, not two separate digits
