# 2108. Find First Palindromic String in the Array
# https://leetcode.com/problems/find-first-palindromic-string-in-the-array/
# Difficulty: Easy
# Pattern: Two pointers (compare both ends)
# Big-O: time O(total letters), space O(1)

class Solution:
    def firstPalindrome(self, words: list[str]) -> str:

        for word in words:
            left = 0
            right = len(word) - 1

            decision = True

            while left < right:

                if word[left] != word[right]:
                    decision = False
                    break

                left += 1
                right -= 1

            if decision:
                return word
        return ""
