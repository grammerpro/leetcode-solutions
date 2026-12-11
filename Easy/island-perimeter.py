# Problem: Island Perimeter
# Topics: Matrix
# Difficulty: Easy
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/island-perimeter/

class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        perimeter = 0
        for row in range(len(grid)):
            for column in range(len(grid[0])):
                if grid[row][column]:
                    perimeter += 4
                    # Each shared edge removes one side from both cells.
                    if row and grid[row - 1][column]:
                        perimeter -= 2
                    if column and grid[row][column - 1]:
                        perimeter -= 2
        return perimeter
