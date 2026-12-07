# 1207. Unique Number of Occurrences
# https://leetcode.com/problems/unique-number-of-occurrences/
# Difficulty: Easy
# Pattern: Dict counter + set uniqueness check
# Big-O: time O(n), space O(n)

class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        count = {}

        for num in arr:
            count[num] = count.get(num, 0) + 1

        return len(count.values()) == len(set(count.values()))
