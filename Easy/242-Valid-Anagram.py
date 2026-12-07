# 242. Valid Anagram
# https://leetcode.com/problems/valid-anagram/
# Difficulty: Easy
# Pattern: Dict as counter
# Big-O: time O(n), space O(1) (at most 26 letters per dict)

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count1 = {}
        count2 = {}
        for letter in t:
            count1[letter] = count1.get(letter, 0) + 1
        for letter in s:
            count2[letter] = count2.get(letter, 0) + 1
        return count1 == count2
