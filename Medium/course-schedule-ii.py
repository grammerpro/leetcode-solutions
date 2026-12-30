# Problem: Course Schedule II
# Topics: Graphs
# Difficulty: Medium
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/course-schedule-ii/

from collections import deque


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        unlocks = [[] for _ in range(numCourses)]
        waiting = [0] * numCourses
        for course, required in prerequisites:
            unlocks[required].append(course)
            waiting[course] += 1
        ready = deque(course for course in range(numCourses) if waiting[course] == 0)
        order = []
        while ready:
            course = ready.popleft()
            order.append(course)
            for following in unlocks[course]:
                waiting[following] -= 1
                if waiting[following] == 0:
                    ready.append(following)
        return order if len(order) == numCourses else []
