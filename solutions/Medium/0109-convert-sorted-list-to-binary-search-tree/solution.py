# ──────────────────────────────────────────────────
# Problem  : 109. Convert Sorted List to Binary Search Tree
# Difficulty: Medium
# Tags     : Linked List, Divide and Conquer, Tree, Binary Search Tree, Binary Tree
# Link     : https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/
# Runtime  : 16 ms (beats 40%)
# Memory   : 25312000 (beats 12%)
# Language : python
# Copyright: (c) 2026 sudhirpvt00-cmd. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def sortedListToBST(self, head):
        # 1. Count total nodes in the linked list
        size = 0
        node = head
        while node:
            size += 1
            node = node.next

        self.curr = head

        # 2. Build the BST via in-order traversal
        def build(left, right):
            if left > right:
                return None

            mid = left + (right - left) // 2

            # Build left subtree first
            left_child = build(left, mid - 1)

            # Current list node becomes the subtree root
            root = TreeNode(self.curr.val)
            root.left = left_child
            self.curr = self.curr.next

            # Build right subtree
            root.right = build(mid + 1, right)
            return root

        return build(0, size - 1)