# ──────────────────────────────────────────────────
# Problem  : 42. Trapping Rain Water
# Difficulty: Hard
# Tags     : Array, Two Pointers, Dynamic Programming, Stack, Monotonic Stack
# Link     : https://leetcode.com/problems/trapping-rain-water/
# Runtime  : 11 ms (beats 58%)
# Memory   : 13428000 (beats 38%)
# Language : python
# Copyright: (c) 2026 sudhirpvt00-cmd. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def trap(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        if not height:
            return 0
        
        left, right = 0, len(height) - 1
        left_max, right_max = height[left], height[right]
        water = 0
        
        while left < right:
            if left_max < right_max:
                left += 1
                left_max = max(left_max, height[left])
                water += left_max - height[left]
            else:
                right -= 1
                right_max = max(right_max, height[right])
                water += right_max - height[right]
                
        return water