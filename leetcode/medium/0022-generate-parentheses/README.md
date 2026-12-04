# Generate Parentheses

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given `n` pairs of parentheses, write a function to  *generate all combinations of well-formed parentheses*.

 

Original
Python3
 **Example 1:** 

```
Input: n = 3
Output: ["((()))","(()())","(())()","()(())","()()()"]

```

 **Example 2:** 

```
Input: n = 1
Output: ["()"]

```

 

 **Constraints:** 

- 1 <= n <= 8

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.1 MB (beats 91.61%)  
**Submitted:** 2026-12-04T17:15:56.492Z  

```py
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        path = []

        def backtrack(open_count, close_count):

            if len(path) == 2 * n:
                result.append("".join(path))
                return

            if open_count < n:
                path.append("(")

                backtrack(open_count + 1, close_count)

                path.pop()

            if close_count < open_count:
                path.append(")")

                backtrack(open_count, close_count + 1)

                path.pop()

        backtrack(0,0)

        return result
```

---

[View on LeetCode](https://leetcode.com/problems/generate-parentheses/)