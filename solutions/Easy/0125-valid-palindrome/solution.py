# ──────────────────────────────────────────────────
# Problem  : 125. Valid Palindrome
# Difficulty: Easy
# Tags     : Two Pointers, String
# Link     : https://leetcode.com/problems/valid-palindrome/
# Runtime  : 17 ms (beats 52%)
# Memory   : 12540000 (beats 80%)
# Language : python
# Copyright: (c) 2026 sudhirpvt00-cmd. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        left , right = 0, len(s) -1

        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True