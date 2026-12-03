# ──────────────────────────────────────────────────
# Problem  : 113. Path Sum II
# Difficulty: Medium
# Tags     : Backtracking, Tree, Depth-First Search, Binary Tree
# Link     : https://leetcode.com/problems/path-sum-ii/
# Runtime  : 4 ms (beats 39%)
# Memory   : 15008000 (beats 58%)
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
    def pathSum(self, root, targetSum):
        """
        :type root: Optional[TreeNode]
        :type targetSum: int
        :rtype: List[List[int]]
        """
        
        result = []

        def dfs(node, remaining_sum, path):
            if not node:
                return

            path.append(node.val)

            if not node.left and not node.right and remaining_sum == node.val:
                result.append(list(path)) 
            else:
                dfs(node.left, remaining_sum -node.val, path)
                dfs(node.right, remaining_sum - node.val, path)

            path.pop()

        dfs(root, targetSum, [])
        return result

        