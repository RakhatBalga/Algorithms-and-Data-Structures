# 1. Two Sum
# https://leetcode.com/problems/two-sum/
# Difficulty: Easy
# Pattern: Dict as memory (number → position)
# Big-O: time O(n), space O(n)

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for i, num in enumerate(nums):
            need = target - num

            if need in seen:
                return [seen[need], i]

            seen[num] = i

        return []
