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
**Runtime:** 2 ms (beats 19.67%)  
**Memory:** 19.3 MB (beats 47.53%)  
**Submitted:** 2026-12-04T17:15:26.151Z  

```py
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res=[]
        def backtrack(curr,opened,close):
            if len(curr)==(n*2):
                res.append("".join(curr))
                return
            if opened!=n:
                curr.append("(")
                backtrack(curr,opened+1,close)
                curr.pop()
            if close<opened:
                curr.append(")")
                backtrack(curr,opened,close+1)
                curr.pop()
        backtrack([],0,0)
        return res
```

---

[View on LeetCode](https://leetcode.com/problems/generate-parentheses/)