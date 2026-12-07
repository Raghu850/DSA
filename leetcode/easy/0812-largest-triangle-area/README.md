# Largest Triangle Area

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array of points on the  **X-Y**  plane `points` where `points[i] = [xi, yi]`, return  *the area of the largest triangle that can be formed by any three different points*. Answers within `10-5` of the actual answer will be accepted.

 

Original
Python3
 **Example 1:** 

```
Input: points = [[0,0],[0,1],[1,0],[0,2],[2,0]]
Output: 2.00000
Explanation: The five points are shown in the above figure. The red triangle is the largest.

```

 **Example 2:** 

```
Input: points = [[1,0],[0,0],[0,1]]
Output: 0.50000

```

 

 **Constraints:** 

- 3 <= points.length <= 50
- -50 <= xi, yi <= 50
- All the given points are unique.

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.5 MB (beats 5.51%)  
**Submitted:** 2026-12-07T14:54:38.020Z  

```py
from itertools import combinations

class Solution:
    def largestTriangleArea(self, points: list[list[int]]) -> float:
        return max(
            abs(getVector(a, b, c)) / 2
            for a, b, c in combinations(getBoundary(points), 3)
        )
def getBoundary(points):
    points = [(a, b) for a, b in points]
    points.sort(key=lambda x: (x[0], x[1]))

    upper = []
    lower = []

    for point in points:

        while len(lower) >= 2 and getVector(lower[-2], lower[-1], point) < 0:
            lower.pop()
        lower.append(point)

        while len(upper) >= 2 and getVector(upper[-2], upper[-1], point) > 0:
            upper.pop()
        upper.append(point)

    return list(set(upper + lower))

def getVector(a, b, c):
    return (b[0] - a[0]) * (b[1] - c[1]) - (b[1] - a[1]) * (b[0] - c[0])
```

---

[View on LeetCode](https://leetcode.com/problems/largest-triangle-area/)