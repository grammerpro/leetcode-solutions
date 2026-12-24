# Problem: K Closest Points to Origin
# Topics: Heaps
# Difficulty: Medium
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/k-closest-points-to-origin/

import heapq


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        return heapq.nsmallest(k, points, key=lambda point: point[0] * point[0] + point[1] * point[1])
