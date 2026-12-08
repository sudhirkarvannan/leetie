# ──────────────────────────────────────────────────
# Problem  : 41. First Missing Positive
# Difficulty: Hard
# Tags     : Array, Hash Table
# Link     : https://leetcode.com/problems/first-missing-positive/
# Runtime  : 96 ms (beats 46%)
# Memory   : 20324000 (beats 36%)
# Language : python
# Copyright: (c) 2026 sudhirpvt00-cmd. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def firstMissingPositive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        
        # Place each number in its target index: nums[i] -> index nums[i] - 1
        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                target_idx = nums[i] - 1
                nums[i], nums[target_idx] = nums[target_idx], nums[i]
                
        # Find the first index that doesn't hold (index + 1)
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
                
        # If 1 through n are all present, the answer is n + 1
        return n + 1