# 1346. Check If N and Its Double Exist
# https://leetcode.com/problems/check-if-n-and-its-double-exist/
# Difficulty: Easy
# Pattern: Set as memory, two possible partners (double or half)
# Big-O: time O(n), space O(n)

class Solution:
    def checkIfExist(self, arr: list[int]) -> bool:
        seen = set()

        for num in arr:
            if num * 2 in seen or num / 2 in seen:
                return True
            seen.add(num)

        return False
