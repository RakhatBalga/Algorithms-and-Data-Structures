# 2395. Find Subarrays With Equal Sum
# https://leetcode.com/problems/find-subarrays-with-equal-sum/
# Difficulty: Easy
# Pattern: Set as memory (sum of each neighbour pair)
# Big-O: time O(n), space O(n)

class Solution:
    def findSubarrays(self, nums: list[int]) -> bool:

        seen = set()

        for i in range(len(nums) - 1):
            need = nums[i] + nums[i + 1]

            if need in seen:
                return True
            seen.add(need)

        return False
