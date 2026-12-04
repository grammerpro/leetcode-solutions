# Problem: Combinations
# Topics: Backtracking
# Difficulty: Medium
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/combinations/

class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        result = []
        current = []

        def extend(start):
            if len(current) == k:
                result.append(current[:])
                return
            # Stop early when too few numbers remain to finish the combination.
            for value in range(start, n - (k - len(current)) + 2):
                current.append(value)
                extend(value + 1)
                current.pop()

        extend(1)
        return result
