# 1941. Check if All Characters Have Equal Number of Occurrences
# https://leetcode.com/problems/check-if-all-characters-have-equal-number-of-occurrences/
# Difficulty: Easy
# Pattern: Dict counter + len(set(values)) == 1
# Big-O: time O(n), space O(1) (at most 26 letters)

class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        count = {}

        for letter in s:
            count[letter] = count.get(letter, 0) + 1

        numbers = count.values()
        unique = set(numbers)

        return len(unique) == 1
