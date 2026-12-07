# 1748. Sum of Unique Elements
# https://leetcode.com/problems/sum-of-unique-elements/
# Difficulty: Easy
# Pattern: Dict counter, then read the counts with .items()
# Big-O: time O(n), space O(n)

class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        total = 0
        for key, value in count.items():
            if value == 1:
                total += key
        return total
