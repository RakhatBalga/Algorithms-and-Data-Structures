# 383. Ransom Note
# https://leetcode.com/problems/ransom-note/
# Difficulty: Easy
# Pattern: Dict counter: count the supply, then use it up
# Big-O: time O(n + m), space O(1) (at most 26 letters)

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        seen1 = {}

        # Step 1: count the supply (magazine)
        for letter in magazine:
            if letter in seen1:
                seen1[letter] += 1
            else:
                seen1[letter] = 1

        # Step 2: use one copy per note letter
        for letter in ransomNote:
            if letter not in seen1 or seen1[letter] == 0:
                return False  # no copy left
            seen1[letter] -= 1  # use one copy

        return True
