# Problem: Intersection of Two Arrays
# Topics: Hash Tables
# Difficulty: Easy
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/intersection-of-two-arrays/

class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        return list(set(nums1) & set(nums2))
