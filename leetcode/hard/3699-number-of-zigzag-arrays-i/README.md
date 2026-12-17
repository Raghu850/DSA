# Number of ZigZag Arrays I

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

You are given three integers `n`, `l`, and `r`.

A **ZigZag** array of length `n` is defined as follows:

- Each element lies in the range `[l, r]`.
- No **two** adjacent elements are equal.
- No **three** consecutive elements form a **strictly increasing** or **strictly decreasing** sequence.

Return the total number of valid **ZigZag** arrays.

Since the answer may be large, return it **modulo** `109 + 7`.

A **sequence** is said to be **strictly increasing** if each element is strictly greater than its previous one (if exists).

A **sequence** is said to be **strictly decreasing** if each element is strictly smaller than its previous one (if exists).

 

Original
Python3
 **Example 1:** 

 **Input:** n = 3, l = 4, r = 5

 **Output:** 2

 **Explanation:** 

There are only 2 valid ZigZag arrays of length `n = 3` using values in the range `[4, 5]`:

- `[4, 5, 4]`
- `[5, 4, 5]`​​​​​​​

 **Example 2:** 

 **Input:** n = 3, l = 1, r = 3

 **Output:** 10

 **Explanation:** 

There are 10 valid ZigZag arrays of length `n = 3` using values in the range `[1, 3]`:

- `[1, 2, 1]`, `[1, 3, 1]`, `[1, 3, 2]`
- `[2, 1, 2]`, `[2, 1, 3]`, `[2, 3, 1]`, `[2, 3, 2]`
- `[3, 1, 2]`, `[3, 1, 3]`, `[3, 2, 3]`

All arrays meet the ZigZag conditions.

 

 **Constraints:** 

- `3 <= n <= 2000`
- `1 <= l < r <= 2000`

## Solution

**Language:** Python  
**Runtime:** 281 ms (beats 99.35%)  
**Memory:** 31.4 MB (beats 9.12%)  
**Submitted:** 2026-12-17T11:47:56.350Z  

```py
from numpy import add, arange, empty, flip, uint64

solutions = empty(1999, dtype=uint64)

def zigZagArrays(n: int, l: int, r: int, solutions=solutions, revs=flip(solutions), units=arange(1, 2000, dtype=uint64)) -> int:
    r -= l
    (solutions := solutions[:r])[:], revs, limit = units[:r], revs[-r:], 0xFFFFFFFFFFFFFFFF // r
    for _ in repeat(None, n - 2 >> 1):
        if limit < add.accumulate(revs, out=revs)[-1]:
            solutions %= 1000000007
        if limit < add.accumulate(solutions, out=solutions)[-1]:
            solutions %= 1000000007
    if n & 1 and limit < add.accumulate(revs, out=revs)[-1]:
        solutions %= 1000000007
    return (solutions.sum().item() << 1) % 1000000007

Solution = repeat(namedtuple("Solution", ("zigZagArrays",))(zigZagArrays)).__next__
```

---

[View on LeetCode](https://leetcode.com/problems/number-of-zigzag-arrays-i/)