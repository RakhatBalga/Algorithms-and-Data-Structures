# 771. Jewels and Stones
# https://leetcode.com/problems/jewels-and-stones/
# Difficulty: Easy
# Pattern: Hash set + counter
# Big-O: time O(n + m), space O(m)   (n = len(stones), m = len(jewels))

class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        seen = set(jewels)
        count = 0
        for letter in stones:
            if letter in seen:      # check the SET, not the string
                count += 1
        return count
