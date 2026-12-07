# Problem: Find the Difference
# Topics: Bit Manipulation
# Difficulty: Easy
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/find-the-difference/

class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        code = 0
        for letter in s:
            code ^= ord(letter)
        for letter in t:
            code ^= ord(letter)
        return chr(code)
