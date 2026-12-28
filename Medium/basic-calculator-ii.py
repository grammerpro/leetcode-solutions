# Problem: Basic Calculator II
# Topics: Stacks
# Difficulty: Medium
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/basic-calculator-ii/

class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        number = 0
        operator = "+"
        for index, char in enumerate(s):
            if char.isdigit():
                number = number * 10 + int(char)
            if char in "+-*/" or index == len(s) - 1:
                if operator == "+":
                    stack.append(number)
                elif operator == "-":
                    stack.append(-number)
                elif operator == "*":
                    stack.append(stack.pop() * number)
                else:
                    top = stack.pop()
                    quotient = abs(top) // number
                    stack.append(quotient if top >= 0 else -quotient)
                if char in "+-*/":
                    operator = char
                number = 0
        return sum(stack)
