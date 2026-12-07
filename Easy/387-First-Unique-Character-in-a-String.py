# 387. First Unique Character in a String
# https://leetcode.com/problems/first-unique-character-in-a-string/
# Difficulty: Easy
# Pattern: Dict counter + 2nd pass in original order
# Big-O: time O(n), space O(1) (≤ 26 letters)

class Solution:
    def firstUniqChar(self, s: str) -> int:
        count = {}

        for letter in s:
            count[letter] = count.get(letter, 0) + 1

        for i, letter in enumerate(s):
            if count[letter] == 1:
                return i

        return -1
