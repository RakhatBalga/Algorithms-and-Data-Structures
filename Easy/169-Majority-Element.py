# 169. Majority Element
# https://leetcode.com/problems/majority-element/
# Difficulty: Easy
# Pattern: Dict counter (count, then check values)
# Big-O: time O(n), space O(n)

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = {}
        majority = len(nums) / 2

        for num in nums:
            count[num] = count.get(num, 0) + 1

        for num in count:
            if count[num] > majority:
                return num
