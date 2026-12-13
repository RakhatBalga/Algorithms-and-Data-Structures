# 2206. Divide Array Into Equal Pairs
# https://leetcode.com/problems/divide-array-into-equal-pairs/
# Difficulty: Easy
# Pattern: Dict counter: every count must be even
# Big-O: time O(n), space O(n)

class Solution:
    def divideArray(self, nums: list[int]) -> bool:
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1
        for num in count.values():
            if num % 2 != 0:
                return False
        return True
