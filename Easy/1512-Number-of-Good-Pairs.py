# 1512. Number of Good Pairs
# https://leetcode.com/problems/number-of-good-pairs/
# Difficulty: Easy
# Pattern: Brute force, all pairs (i < j)
# Big-O: time O(n²), space O(1)

class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        pairs = 0
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    pairs += 1
        return pairs
