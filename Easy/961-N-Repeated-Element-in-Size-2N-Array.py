# 961. N-Repeated Element in Size 2N Array
# https://leetcode.com/problems/n-repeated-element-in-size-2n-array/
# Difficulty: Easy
# Pattern: Hash set: seen before?
# Big-O: time O(n), space O(n)

class Solution:
    def repeatedNTimes(self, nums: list[int]) -> int:
        seen = set()

        for i, num in enumerate(nums):
            if num in seen:
                return num
            seen.add(num)

        return False
