# Sum of Two Integers

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given two integers `a` and `b`, return *the sum of the two integers without using the operators* `+` *and* `-`.

 

Original
Python3
 **Example 1:** 

```
Input: a = 1, b = 2
Output: 3

```

 **Example 2:** 

```
Input: a = 2, b = 3
Output: 5

```

 

 **Constraints:** 

- `-1000 <= a, b <= 1000`

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.3 MB (beats 26.05%)  
**Submitted:** 2026-12-28T13:34:46.791Z  

```py
class Solution:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF
        MAX_INT = 0x7FFFFFFF

        while b != 0:
            carry = (a & b) & MASK
            a = (a ^ b) & MASK
            b = (carry << 1) & MASK

        # handle negative numbers
        return a if a <= MAX_INT else ~(a ^ MASK)
```

---

[View on LeetCode](https://leetcode.com/problems/sum-of-two-integers/)