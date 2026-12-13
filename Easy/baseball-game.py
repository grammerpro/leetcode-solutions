# Problem: Baseball Game
# Topics: Stacks
# Difficulty: Easy
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/baseball-game/

class Solution:
    def calPoints(self, operations: List[str]) -> int:
        scores = []
        for operation in operations:
            if operation == "+":
                scores.append(scores[-1] + scores[-2])
            elif operation == "D":
                scores.append(2 * scores[-1])
            elif operation == "C":
                scores.pop()
            else:
                scores.append(int(operation))
        return sum(scores)
