# 1394. Find Lucky Integer in an Array
# https://leetcode.com/problems/find-lucky-integer-in-an-array/
# Difficulty: Easy
# Pattern: dict counter + running best (max, start -1)
# Big-O: time O(n), space O(n)

class Solution:
    def findLucky(self, arr: list[int]) -> int:
        count = {}

        for num in arr:
            count[num] = count.get(num, 0) + 1

        best = -1

        for num in count:
            if count[num] == num:
                best = max(best, num)

        return best
