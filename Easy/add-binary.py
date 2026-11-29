# Problem: Add Binary
# Topics: Strings
# Difficulty: Easy
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/add-binary/

class Solution:
    def addBinary(self, a: str, b: str) -> str:
        digits = []
        i, j, carry = len(a) - 1, len(b) - 1, 0
        while i >= 0 or j >= 0 or carry:
            total = carry
            if i >= 0:
                total += ord(a[i]) - ord("0")
                i -= 1
            if j >= 0:
                total += ord(b[j]) - ord("0")
                j -= 1
            digits.append(str(total % 2))
            carry = total // 2
        return "".join(reversed(digits))
