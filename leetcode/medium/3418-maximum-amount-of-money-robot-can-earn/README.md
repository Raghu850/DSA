# Maximum Amount of Money Robot Can Earn

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given an `m x n` grid. A robot starts at the top-left corner of the grid `(0, 0)` and wants to reach the bottom-right corner `(m - 1, n - 1)`. The robot can move either right or down at any point in time.

The grid contains a value `coins[i][j]` in each cell:

- If `coins[i][j] >= 0`, the robot gains that many coins.
- If `coins[i][j] < 0`, the robot encounters a robber, and the robber steals the **absolute** value of `coins[i][j]` coins.

The robot has a special ability to **neutralize robbers** in at most **2 cells** on its path, preventing them from stealing coins in those cells.

 **Note:** The robot's total coins can be negative.

Return the **maximum** profit the robot can gain on the route.

 

Original
Python3
 **Example 1:** 

 **Input:** coins = [[0,1,-1],[1,-2,3],[2,-3,4]]

 **Output:** 8

 **Explanation:** 

An optimal path for maximum coins is:

- Start at `(0, 0)` with `0` coins (total coins = `0`).
- Move to `(0, 1)`, gaining `1` coin (total coins = `0 + 1 = 1`).
- Move to `(1, 1)`, where there's a robber stealing `2` coins. The robot uses one neutralization here, avoiding the robbery (total coins = `1`).
- Move to `(1, 2)`, gaining `3` coins (total coins = `1 + 3 = 4`).
- Move to `(2, 2)`, gaining `4` coins (total coins = `4 + 4 = 8`).

 **Example 2:** 

 **Input:** coins = [[10,10,10],[10,10,10]]

 **Output:** 40

 **Explanation:** 

An optimal path for maximum coins is:

- Start at `(0, 0)` with `10` coins (total coins = `10`).
- Move to `(0, 1)`, gaining `10` coins (total coins = `10 + 10 = 20`).
- Move to `(0, 2)`, gaining another `10` coins (total coins = `20 + 10 = 30`).
- Move to `(1, 2)`, gaining the final `10` coins (total coins = `30 + 10 = 40`).

 

 **Constraints:** 

- `m == coins.length`
- `n == coins[i].length`
- `1 <= m, n <= 500`
- `-1000 <= coins[i][j] <= 1000`

## Solution

**Language:** Python  
**Runtime:** 287 ms (beats 99.21%)  
**Memory:** 45.8 MB (beats 81.75%)  
**Submitted:** 2027-01-02T15:38:45.671Z  

```py
class Solution:
    def maximumAmount(self, coins: List[List[int]]) -> int:
        n = len(coins[0])
        N = -10**12
        A = [N] * n; B = [N] * n; C = [N] * n
        A[0] = B[0] = C[0] = 0
        for row in coins:
            a = b = c = N
            for j, x in enumerate(row):
                if A[j] > a: a = A[j]
                if B[j] > b: b = B[j]
                if C[j] > c: c = C[j]
                if x >= 0:
                    a += x; b += x; c += x
                else:
                    c = c + x if c + x > b else b
                    b = b + x if b + x > a else a
                    a += x
                A[j] = a; B[j] = b; C[j] = c
        return C[-1]
```

---

[View on LeetCode](https://leetcode.com/problems/maximum-amount-of-money-robot-can-earn/)