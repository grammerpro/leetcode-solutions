# Problem: Hamming Distance
# Topics: Bit Manipulation
# Difficulty: Easy
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/hamming-distance/

class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        difference = x ^ y
        count = 0
        while difference:
            difference &= difference - 1
            count += 1
        return count
