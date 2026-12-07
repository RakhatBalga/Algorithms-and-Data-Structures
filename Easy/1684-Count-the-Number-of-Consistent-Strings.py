# 1684. Count the Number of Consistent Strings
# https://leetcode.com/problems/count-the-number-of-consistent-strings/
# Difficulty: Easy
# Pattern: Set as memory + subset check
# Big-O: time O(total letters), space O(1) (at most 26 letters)

class Solution:
    def countConsistentStrings(self, allowed: str, words: list[str]) -> int:

        seen = set()

        count = 0

        for ch in allowed:
            seen.add(ch)

        for word in words:
            if set(word) <= seen:
                count += 1

        return count
