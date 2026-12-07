# 219. Contains Duplicate II
# https://leetcode.com/problems/contains-duplicate-ii/
# Difficulty: Easy
# Pattern: Dict as memory (number → last position)
# Big-O: time O(n), space O(n)

class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        seen = {}

        for i, num in enumerate(nums):
            if num in seen and abs(i - seen[num]) <= k:
                return True
            seen[num] = i

        return False
