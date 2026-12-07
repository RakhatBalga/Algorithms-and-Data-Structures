# 1832. Check if the Sentence Is Pangram
# https://leetcode.com/problems/check-if-the-sentence-is-pangram/
# Difficulty: Easy
# Pattern: Dict counter / set, then len
# Big-O: time O(n), space O(1) (≤ 26 letters)

class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        count = {}
        for letter in sentence:
            count[letter] = count.get(letter, 0) + 1

        if len(count) == 26:
            return True
        return False
