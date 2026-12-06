# ──────────────────────────────────────────────────
# Problem  : 114. Flatten Binary Tree to Linked List
# Difficulty: Medium
# Tags     : Linked List, Stack, Tree, Depth-First Search, Binary Tree
# Link     : https://leetcode.com/problems/flatten-binary-tree-to-linked-list/
# Runtime  : 0 ms (beats 100%)
# Memory   : 12468000 (beats 88%)
# Language : python
# Copyright: (c) 2026 sudhirpvt00-cmd. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def flatten(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: None Do not return anything, modify root in-place instead.
        """

        curr = root
        while curr:
            if curr.left:
                prev = curr.left
                while prev.right:
                    prev = prev.right

                prev.right = curr.right
                curr.right = curr.left
                curr.left = None
            curr = curr.right
        