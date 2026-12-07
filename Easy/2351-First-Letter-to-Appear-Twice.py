# 2351. First Letter to Appear Twice
# https://leetcode.com/problems/first-letter-to-appear-twice/
# Difficulty: Easy
# Pattern: Hash set
# Big-O: time O(n), space O(1) (at most 26 letters)

class Solution:
    def repeatedCharacter(self, s: str) -> str:
        seen = set()
        for letter in s:
            if letter in seen:
                return letter
            seen.add(letter)
