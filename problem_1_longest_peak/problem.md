# Problem 1: Longest Peak

## Description

You are given an array `A` of integers. Your task is to find the **length of the longest possible "peak"** that can be formed from the elements of the array.

A **peak** is a sequence where values strictly increase up to a maximum, then strictly decrease — like a mountain:

```
1, 2, 3, 4, 3, 2, 1
         ^
       (peak)
```

### Rules

1. You may **rearrange the elements** of the array in any order.
2. **Duplicate values** can appear at most **twice** in the peak — once on the ascending side and once on the descending side.
3. A sequence that is only ascending or only descending also counts as a valid peak.
4. Return the **integer length** of the longest peak (not the array itself).

## Examples

| Input | Output | Explanation |
|-------|--------|-------------|
| `[1, 3, 5, 4, 2]` | `5` | All unique — full mountain: `1,2,3,4,5` or `5,4,3,2,1` or `1,2,5,4,3` etc. Length = 5 |
| `[1, 2]` | `2` | Only 2 unique values — `1,2` or `2,1`. Length = 2 |
| `[2, 3, 3, 2, 2, 2, 1]` | `4` | Unique values: 1(×1), 2(×3), 3(×2). Best peak: `1,2,3,2` or `2,3,2,1`. Length = 4 |
| `[1, 2, 3, 4, 4, 5]` | `6` | 4 appears twice → both sides: `1,2,3,4,5,4`. Length = 6 |

## Key Insight

For each unique value in the array:
- If it appears **1 time** → contributes **1** to the peak (one side only)
- If it appears **2+ times** → contributes **2** to the peak (both ascending and descending sides)
- The **maximum value** is always the tip of the peak → contributes exactly **1** (regardless of frequency)

So the formula is:
```
total = 1 (tip)
      + sum(min(freq[v], 2) for each non-tip unique value v)
```

## Function Signature

```python
def longest_peak(A: list[int]) -> int:
    pass
```
