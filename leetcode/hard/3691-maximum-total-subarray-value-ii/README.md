# Maximum Total Subarray Value II

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

You are given an integer array `nums` of length `n` and an integer `k`.

You must select  **exactly**  `k`  **distinct**  subarrays `nums[l..r]` of `nums`. Subarrays may overlap, but the exact same subarray (same `l` and `r`)  **cannot**  be chosen more than once.

The  **value**  of a subarray `nums[l..r]` is defined as: `max(nums[l..r]) - min(nums[l..r])`.

The  **total value**  is the sum of the  **values**  of all chosen subarrays.

Return the  **maximum**  possible total value you can achieve.

 

Original
Python3
 **Example 1:** 

 **Input:**  nums = [1,3,2], k = 2

 **Output:**  4

 **Explanation:** 

One optimal approach is:

- Choose nums[0..1] = [1, 3]. The maximum is 3 and the minimum is 1, giving a value of 3 - 1 = 2.
- Choose nums[0..2] = [1, 3, 2]. The maximum is still 3 and the minimum is still 1, so the value is also 3 - 1 = 2.

Adding these gives `2 + 2 = 4`.

 **Example 2:** 

 **Input:**  nums = [4,2,5,1], k = 3

 **Output:**  12

 **Explanation:** 

One optimal approach is:

- Choose nums[0..3] = [4, 2, 5, 1]. The maximum is 5 and the minimum is 1, giving a value of 5 - 1 = 4.
- Choose nums[1..3] = [2, 5, 1]. The maximum is 5 and the minimum is 1, so the value is also 4.
- Choose nums[2..3] = [5, 1]. The maximum is 5 and the minimum is 1, so the value is again 4.

Adding these gives `4 + 4 + 4 = 12`.

 

 **Constraints:** 

- 1 <= n == nums.length <= 5 * 10​​​​​​​4
- 0 <= nums[i] <= 109
- 1 <= k <= min(105, n * (n + 1) / 2)

## Solution

**Language:** Python  
**Runtime:** 1390 ms (beats 99.53%)  
**Memory:** 43.1 MB (beats 73.24%)  
**Submitted:** 2026-12-03T12:46:20.918Z  

```py
import heapq
from typing import List

class Solution:
    def maxTotalValue(self, nums: List[int], k: int) -> int:
        n = len(nums)
        mx = [nums]
        mn = [nums]
        j = 1
        while (1 << j) <= n:
            h = 1 << (j - 1)
            pm, pn = mx[-1], mn[-1]
            mx.append(list(map(max, pm[:-h], pm[h:])))
            mn.append(list(map(min, pn[:-h], pn[h:])))
            j += 1

        def val(l, r):
            t = (r - l + 1).bit_length() - 1
            a, b = mx[t], mn[t]
            s = r - (1 << t) + 1
            return max(a[l], a[s]) - min(b[l], b[s])

        heap = [(-val(l, n - 1), l, n - 1) for l in range(n)]
        heapq.heapify(heap)
        total = 0
        for _ in range(k):
            v, l, r = heapq.heappop(heap)
            total -= v
            if r > l:
                heapq.heappush(heap, (-val(l, r - 1), l, r - 1))
        return total
```

---

[View on LeetCode](https://leetcode.com/problems/maximum-total-subarray-value-ii/)