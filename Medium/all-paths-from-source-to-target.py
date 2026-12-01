# Problem: All Paths From Source to Target
# Topics: Graphs
# Difficulty: Medium
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/all-paths-from-source-to-target/

class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        target = len(graph) - 1
        paths = []
        stack = [[0]]
        while stack:
            path = stack.pop()
            if path[-1] == target:
                paths.append(path)
                continue
            for neighbor in graph[path[-1]]:
                stack.append(path + [neighbor])
        return paths
