# Group Anagrams

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array of strings `strs`, group the anagrams together. You can return the answer in **any order**.

 

Original
Python3
 **Example 1:** 

 **Input:** strs = ["eat","tea","tan","ate","nat","bat"]

 **Output:** [["bat"],["nat","tan"],["ate","eat","tea"]]

 **Explanation:** 

- There is no string in strs that can be rearranged to form `"bat"`.
- The strings `"nat"` and `"tan"` are anagrams as they can be rearranged to form each other.
- The strings `"ate"`, `"eat"`, and `"tea"` are anagrams as they can be rearranged to form each other.

 **Example 2:** 

 **Input:** strs = [""]

 **Output:** [[""]]

 **Example 3:** 

 **Input:** strs = ["a"]

 **Output:** [["a"]]

 

 **Constraints:** 

- `1 <= strs.length <= 104`
- `0 <= strs[i].length <= 100`
- `strs[i]` consists of lowercase English letters.

## Solution

**Language:** Python  
**Runtime:** 10 ms (beats 97.15%)  
**Memory:** 21.6 MB (beats 98.41%)  
**Submitted:** 2026-12-16T16:31:44.703Z  

```py
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
       d={}
       for i in strs:
        k="".join(sorted(i))
        if k in d:
            d[k].append(i)
        else:
            d[k]=[i]
       return list(d.values())
```

---

[View on LeetCode](https://leetcode.com/problems/group-anagrams/)