# Minimum Score Triangulation of Polygon

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You have a convex `n`-sided polygon where each vertex has an integer value. You are given an integer array `values` where `values[i]` is the value of the `ith` vertex in **clockwise order**.

 **Polygon** **triangulation** is a process where you divide a polygon into a set of triangles and the vertices of each triangle must also be vertices of the original polygon. Note that no other shapes other than triangles are allowed in the division. This process will result in `n - 2` triangles.

You will **triangulate** the polygon. For each triangle, the *weight* of that triangle is the product of the values at its vertices. The total score of the triangulation is the sum of these *weights* over all `n - 2` triangles.

Return the *minimum possible score* that you can achieve with some **triangulation** of the polygon.

 

Original
Python3
 **Example 1:** 

 **Input:** values = [1,2,3]

 **Output:** 6

 **Explanation:** The polygon is already triangulated, and the score of the only triangle is 6.

 **Example 2:** 

 **Input:** values = [3,7,4,5]

 **Output:** 144

 **Explanation:** There are two triangulations, with possible scores: 3 *7* 5 + 4 *5* 7 = 245, or 3 *4* 5 + 3 *4* 7 = 144. The minimum score is 144.

 **Example 3:** 

**
​​​​​​​**

 **Input:** values = [1,3,1,4,1,5]

 **Output:** 13

 **Explanation:** The minimum score triangulation is 1 *1* 3 + 1 *1* 4 + 1 *1* 5 + 1 *1* 1 = 13.

 

 **Constraints:** 

- `n == values.length`
- `3 <= n <= 50`
- `1 <= values[i] <= 100`

## Solution

**Language:** Python  
**Runtime:** 19 ms (beats 98.14%)  
**Memory:** 19.2 MB (beats 77.72%)  
**Submitted:** 2026-12-29T17:42:06.365Z  

```py
from typing import List


class Solution:
    def minScoreTriangulation(self, values: List[int]) -> int:
        n = len(values)
        dp = [[0] * n for _ in range(n)]

        # span = j - i; we need at least 3 vertices (span >= 2) to form a triangle
        for span in range(2, n):
            for i in range(n - span):
                j = i + span
                best = float("inf")
                base_prod = values[i] * values[j]

                for k in range(i + 1, j):
                    cost = dp[i][k] + dp[k][j] + base_prod * values[k]
                    if cost < best:
                        best = cost

                dp[i][j] = int(best)

        return dp[0][n - 1]
```

---

[View on LeetCode](https://leetcode.com/problems/minimum-score-triangulation-of-polygon/)