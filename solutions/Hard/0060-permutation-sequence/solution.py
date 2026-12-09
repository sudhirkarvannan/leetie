# ──────────────────────────────────────────────────
# Problem  : 60. Permutation Sequence
# Difficulty: Hard
# Tags     : Math, Recursion
# Link     : https://leetcode.com/problems/permutation-sequence/
# Runtime  : 0 ms (beats 0%)
# Memory   : 12240000 (beats 0%)
# Language : python
# Copyright: (c) 2026 sudhirpvt00-cmd. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

import math

class Solution(object):
    def getPermutation(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: str
        """
        numbers = [str(i) for i in range(1, n + 1)]
        k -= 1  # Convert k to 0-based index
        res = []

        for i in range(n - 1, -1, -1):
            fact = math.factorial(i)
            idx, k = divmod(k, fact)
            res.append(numbers.pop(idx))

        return "".join(res)