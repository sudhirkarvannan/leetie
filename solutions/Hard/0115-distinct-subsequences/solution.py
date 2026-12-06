# ──────────────────────────────────────────────────
# Problem  : 115. Distinct Subsequences
# Difficulty: Hard
# Tags     : String, Dynamic Programming
# Link     : https://leetcode.com/problems/distinct-subsequences/
# Runtime  : 228 ms (beats 97%)
# Memory   : 12264000 (beats 80%)
# Language : python
# Copyright: (c) 2026 sudhirpvt00-cmd. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def numDistinct(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: int
        """
        
        n, m = len(s), len(t)
        if m > n:
            return 0

        dp = [0] * (m +1)
        dp[0] = 1

        for i in range(1, n +1):
            for j in range(min(i, m), 0, -1):
                if s[i -1] == t[j - 1]:
                    dp[j] += dp[j - 1]

        return dp[m]