# ──────────────────────────────────────────────────
# Problem  : 117. Populating Next Right Pointers in Each Node II
# Difficulty: Medium
# Tags     : Linked List, Tree, Depth-First Search, Breadth-First Search, Binary Tree
# Link     : https://leetcode.com/problems/populating-next-right-pointers-in-each-node-ii/
# Runtime  : 30 ms (beats 82%)
# Memory   : 14796000 (beats 29%)
# Language : python
# Copyright: (c) 2026 sudhirpvt00-cmd. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

"""
# Definition for a Node.
class Node(object):
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""

class Solution(object):
    def connect(self, root):
        """
        :type root: Node
        :rtype: Node
        """
        curr = root

        while curr:
            dummy = Node(0)
            tail = dummy

            while curr:
                if curr.left:
                    tail.next = curr.left
                    tail = tail.next
                if curr.right:
                    tail.next = curr.right
                    tail = tail.next
                curr = curr.next

            curr = dummy.next
        return root
        