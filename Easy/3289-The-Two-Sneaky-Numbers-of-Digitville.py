# 3289. The Two Sneaky Numbers of Digitville
# https://leetcode.com/problems/the-two-sneaky-numbers-of-digitville/
# Difficulty: Easy
# Pattern: Dict counter, then read the counts
# Big-O: time O(n), space O(n)

class Solution:
    def getSneakyNumbers(self, nums: list[int]) -> list[int]:
        count = {}
        result = []
        for num in nums:
            count[num] = count.get(num, 0) + 1

        for num in count:
            if count[num] == 2:
                result.append(num)
        return result
