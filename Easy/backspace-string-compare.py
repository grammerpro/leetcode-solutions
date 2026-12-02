# Problem: Backspace String Compare
# Topics: Stacks
# Difficulty: Easy
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/backspace-string-compare/

class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def typed(text):
            stack = []
            for char in text:
                if char != "#":
                    stack.append(char)
                elif stack:
                    stack.pop()
            return stack

        return typed(s) == typed(t)
