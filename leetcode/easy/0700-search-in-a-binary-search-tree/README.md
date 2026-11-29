# Search in a Binary Search Tree

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given the `root` of a binary search tree (BST) and an integer `val`.

Find the node in the BST that the node's value equals `val` and return the subtree rooted with that node. If such a node does not exist, return `null`.

 

 **Example 1:** 

```
Input: root = [4,2,7,1,3], val = 2
Output: [2,1,3]

```

 **Example 2:** 

```
Input: root = [4,2,7,1,3], val = 5
Output: []

```

 

 **Constraints:** 

- The number of nodes in the tree is in the range [1, 5000].
- 1 <= Node.val <= 107
- root is a binary search tree.
- 1 <= val <= 107

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 20.8 MB (beats 76.83%)  
**Submitted:** 2026-11-29T12:01:31.714Z  

```py
class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root:
            return None
        
        if root.val == val:
            return root
        elif root.val > val:
            return self.searchBST(root.left, val)
        else:
            return self.searchBST(root.right, val)
```

---

[View on LeetCode](https://leetcode.com/problems/search-in-a-binary-search-tree/)