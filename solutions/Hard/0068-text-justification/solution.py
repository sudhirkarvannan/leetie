# ──────────────────────────────────────────────────
# Problem  : 68. Text Justification
# Difficulty: Hard
# Tags     : Array, String, Simulation
# Link     : https://leetcode.com/problems/text-justification/
# Runtime  : 0 ms (beats 100%)
# Memory   : 12204000 (beats 26%)
# Language : python
# Copyright: (c) 2026 sudhirpvt00-cmd. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def fullJustify(self, words, maxWidth):
        """
        :type words: List[str]
        :type maxWidth: int
        :rtype: List[str]
        """
        res = []
        line = []
        line_len = 0

        for word in words:
            # Check if adding `word` (plus at least 1 space per existing word) exceeds maxWidth
            if line_len + len(line) + len(word) > maxWidth:
                # Distribute remaining spaces evenly across slots between words
                spaces_needed = maxWidth - line_len
                slots = len(line) - 1

                if slots == 0:
                    # Single-word line: left-justify
                    res.append(line[0] + " " * spaces_needed)
                else:
                    base_space, extra = divmod(spaces_needed, slots)
                    for i in range(extra):
                        line[i] += " "
                    res.append((" " * base_space).join(line))

                line = []
                line_len = 0

            line.append(word)
            line_len += len(word)

        # Last line: left-justified with single spaces between words
        last_line = " ".join(line)
        res.append(last_line + " " * (maxWidth - len(last_line)))

        return res