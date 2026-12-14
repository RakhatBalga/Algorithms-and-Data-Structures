# 1768. Merge Strings Alternately
# https://leetcode.com/problems/merge-strings-alternately/
# Difficulty: Easy
# Pattern: Two pointers: two words side by side
# Big-O: time O(n + m), space O(n + m)

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        result = ""
        i = 0

        while i < len(word1) or i < len(word2):
            if i < len(word1):
                result += word1[i]

            if i < len(word2):
                result += word2[i]

            i += 1
        return result
