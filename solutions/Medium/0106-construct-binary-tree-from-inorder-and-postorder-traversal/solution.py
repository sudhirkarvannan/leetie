# ──────────────────────────────────────────────────
# Problem  : 106. Construct Binary Tree from Inorder and Postorder Traversal
# Difficulty: Medium
# Tags     : Array, Hash Table, Divide and Conquer, Tree, Binary Tree
# Link     : https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/
# Runtime  : 8 ms (beats 80%)
# Memory   : 17232000 (beats 77%)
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
    def buildTree(self, inorder, postorder):
        """
        :type inorder: List[int]
        :type postorder: List[int]
        :rtype: Optional[TreeNode]
        """
        idx_map = {val: i for i, val in enumerate(inorder)}
        self.post_idx = len(postorder) - 1

        def helper(in_start, in_end):
            if in_start > in_end:
                return None

            root_val = postorder[self.post_idx]
            self.post_idx -= 1
            root = TreeNode(root_val)

            in_idx = idx_map[root_val]

            root.right = helper(in_idx + 1, in_end)
            root.left = helper(in_start, in_idx - 1)

            return root

        return helper(0, len(inorder)- 1)