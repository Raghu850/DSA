# Count the Number of Special Characters I

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given a string `word`. A letter is called  **special**  if it appears  **both**  in lowercase and uppercase in `word`.

Return the number of  **special**  letters in `word`.

 

Original
Python3
 **Example 1:** 

 **Input:**  word = "aaAbcBC"

 **Output:**  3

 **Explanation:** 

The special characters in `word` are `'a'`, `'b'`, and `'c'`.

 **Example 2:** 

 **Input:**  word = "abc"

 **Output:**  0

 **Explanation:** 

No character in `word` appears in uppercase.

 **Example 3:** 

 **Input:**  word = "abBCab"

 **Output:**  1

 **Explanation:** 

The only special character in `word` is `'b'`.

 

 **Constraints:** 

- 1 <= word.length <= 50
- word consists of only lowercase and uppercase English letters.

## Solution

**Language:** Python  
**Runtime:** 3 ms (beats 24.67%)  
**Memory:** 19.3 MB (beats 15.39%)  
**Submitted:** 2026-12-02T17:16:42.239Z  

```py
class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        uppers = set()
        lowers = set()
        checked = set()
        count = 0
        for i in range(len(word)):
            if word[i].isupper():
                uppers.add(word[i])
                tolower = chr(ord(word[i]) + 32)
                if (tolower in lowers) and (tolower not in checked):
                    count += 1
                    checked.add(tolower)
            elif word[i].islower():
                lowers.add(word[i])
                toupper = chr(ord(word[i]) - 32)
                if (toupper in uppers) and (word[i] not in checked):
                    count += 1
                    checked.add(word[i])
        return count
```

---

[View on LeetCode](https://leetcode.com/problems/count-the-number-of-special-characters-i/)