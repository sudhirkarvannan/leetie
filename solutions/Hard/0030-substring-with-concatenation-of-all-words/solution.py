# ──────────────────────────────────────────────────
# Problem  : 30. Substring with Concatenation of All Words
# Difficulty: Hard
# Tags     : Hash Table, String, Sliding Window
# Link     : https://leetcode.com/problems/substring-with-concatenation-of-all-words/
# Runtime  : 42 ms (beats 24%)
# Memory   : 12592000 (beats 100%)
# Language : python
# Copyright: (c) 2026 sudhirpvt00-cmd. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

from collections import Counter

class Solution(object):
    def findSubstring(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: List[int]
        """
        if not s or not words:
            return []
        
        word_len = len(words[0])
        word_count = len(words)
        total_len = word_len * word_count
        n = len(s)
        
        if n < total_len:
            return []
        
        target_counts = Counter(words)
        result = []
        
        # Try each possible starting offset within one word's length
        for i in range(word_len):
            left = i
            right = i
            current_counts = Counter()
            words_matched = 0
            
            # Slide the window in steps of word_len
            while right + word_len <= n:
                word = s[right:right + word_len]
                right += word_len
                
                if word in target_counts:
                    current_counts[word] += 1
                    words_matched += 1
                    
                    # If we have too many occurrences of 'word', shrink from the left
                    while current_counts[word] > target_counts[word]:
                        left_word = s[left:left + word_len]
                        current_counts[left_word] -= 1
                        words_matched -= 1
                        left += word_len
                    
                    # If all words match, record the starting index
                    if words_matched == word_count:
                        result.append(left)
                else:
                    # Invalid word encountered; reset the window
                    current_counts.clear()
                    words_matched = 0
                    left = right
                    
        return result