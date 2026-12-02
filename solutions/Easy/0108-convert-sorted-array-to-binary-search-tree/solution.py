# ──────────────────────────────────────────────────
# Problem  : 108. Convert Sorted Array to Binary Search Tree
# Difficulty: Easy
# Tags     : Array, Divide and Conquer, Tree, Binary Search Tree, Binary Tree
# Link     : https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/
# Runtime  : 6 ms (beats 75%)
# Memory   : 14840000 (beats 99%)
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
    def sortedArrayToBST(self, nums):
        """
        :type nums: List[int]
        :rtype: Optional[TreeNode]
        """
        def build(left, right):
            if left > right:
                return None

            mid = (left + right) // 2
            root = TreeNode(nums[mid])
            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)
            return root 

        return build(0, len(nums) - 1)