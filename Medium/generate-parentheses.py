# Problem: Generate Parentheses
# Topics: Backtracking
# Difficulty: Medium
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/generate-parentheses/

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        answer = []

        def build(current, opened, closed):
            if len(current) == 2 * n:
                answer.append("".join(current))
                return
            if opened < n:
                current.append("(")
                build(current, opened + 1, closed)
                current.pop()
            if closed < opened:
                current.append(")")
                build(current, opened, closed + 1)
                current.pop()

        build([], 0, 0)
        return answer
