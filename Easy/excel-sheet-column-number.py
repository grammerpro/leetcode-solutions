# Problem: Excel Sheet Column Number
# Topics: Math
# Difficulty: Easy
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/excel-sheet-column-number/

class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        number = 0
        for letter in columnTitle:
            number = number * 26 + ord(letter) - ord("A") + 1
        return number
