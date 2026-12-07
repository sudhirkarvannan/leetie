# ──────────────────────────────────────────────────
# Problem  : 103. Binary Tree Zigzag Level Order Traversal
# Difficulty: Medium
# Tags     : Tree, Breadth-First Search, Binary Tree
# Link     : https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/
# Runtime  : 1 ms (beats 24%)
# Memory   : 12704000 (beats 12%)
# Language : python
# Copyright: (c) 2026 sudhirpvt00-cmd. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

from collections import deque

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution(object):
    def zigzagLevelOrder(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[List[int]]
        """
        if not root:
            return []
        
        result = []
        queue = deque([root])
        left_to_right = True
        
        while queue:
            level_size = len(queue)
            level = deque()
            
            for _ in range(level_size):
                node = queue.popleft()
                
                # Append to the right for L->R, or prepend to the left for R->L
                if left_to_right:
                    level.append(node.val)
                else:
                    level.appendleft(node.val)
                
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            
            result.append(list(level))
            left_to_right = not left_to_right
            
        return result