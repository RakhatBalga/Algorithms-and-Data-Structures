# 2441. Largest Positive Integer That Exists With Its Negative
# https://leetcode.com/problems/largest-positive-integer-that-exists-with-its-negative/
# Difficulty: Easy
# Pattern: Set as memory (partner = -num) + running best
# Big-O: time O(n), space O(n)

class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        seen = set()

        best = -1

        for num in nums:
            if -num in seen:
                best = max(best, abs(num))
            seen.add(num)
        return best
