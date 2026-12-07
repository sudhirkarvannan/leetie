# ──────────────────────────────────────────────────
# Problem  : 76. Minimum Window Substring
# Difficulty: Hard
# Tags     : Hash Table, String, Sliding Window
# Link     : https://leetcode.com/problems/minimum-window-substring/
# Runtime  : 111 ms (beats 57%)
# Memory   : 13052000 (beats 60%)
# Language : python
# Copyright: (c) 2026 sudhirpvt00-cmd. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

from collections import Counter

class Solution(object):
    def minWindow(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        if not s or not t or len(s) < len(t):
            return ""
        
        need = Counter(t)
        window = {}
        
        have = 0
        required = len(need)
        
        res_len = float("inf")
        res_range = [-1, -1]
        left = 0
        
        for right, char in enumerate(s):
            # Expand the window to the right
            window[char] = window.get(char, 0) + 1
            
            # Check if the current character's frequency matches what is needed
            if char in need and window[char] == need[char]:
                have += 1
            
            # Contract the window from the left while it remains valid
            while have == required:
                # Update the minimum window found so far
                if (right - left + 1) < res_len:
                    res_len = right - left + 1
                    res_range = [left, right]
                
                # Pop the leftmost character from the window
                left_char = s[left]
                window[left_char] -= 1
                if left_char in need and window[left_char] < need[left_char]:
                    have -= 1
                left += 1
                
        l, r = res_range
        return s[l : r + 1] if res_len != float("inf") else ""