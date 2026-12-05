# ──────────────────────────────────────────────────
# Problem  : 10. Regular Expression Matching
# Difficulty: Hard
# Tags     : String, Dynamic Programming, Recursion
# Link     : https://leetcode.com/problems/regular-expression-matching/
# Runtime  : 12 ms (beats 73%)
# Memory   : 12084000 (beats 89%)
# Language : python
# Copyright: (c) 2026 sudhirpvt00-cmd. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def isMatch(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: bool
        """
        m, n = len(s), len(p)
        dp = [[False] * (n +1) for _ in range(m +1)]
        dp[m][n] = True

        for i in range(m, -1, -1):
            for j in range(n- 1, -1, -1):
                first_match = i < m and (p[j] == s[i] or p[j] == '.')

                if j + 1 < n and p[j + 1] == '*':
                    dp[i][j] = dp[i][j + 2] or (first_match and dp[i + 1][j])
                else:
                    dp[i][j] = first_match and dp[i + 1][j +1]
        return dp[0][0]