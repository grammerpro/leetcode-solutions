# Problem: IPO
# Topics: Heaps
# Difficulty: Hard
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/ipo/

import heapq


class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        projects = sorted(zip(capital, profits))
        affordable = []
        index = 0
        for _ in range(k):
            while index < len(projects) and projects[index][0] <= w:
                heapq.heappush(affordable, -projects[index][1])
                index += 1
            if not affordable:
                break
            w -= heapq.heappop(affordable)
        return w
