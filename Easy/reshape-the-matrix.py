# Problem: Reshape the Matrix
# Topics: Matrix
# Difficulty: Easy
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/reshape-the-matrix/

class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        if len(mat) * len(mat[0]) != r * c:
            return mat
        values = [value for row in mat for value in row]
        return [values[start:start + c] for start in range(0, r * c, c)]
