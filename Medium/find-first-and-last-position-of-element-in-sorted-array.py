# Problem: Find First and Last Position of Element in Sorted Array
# Topics: Binary Search
# Difficulty: Medium
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/

class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def lower_bound(value):
            low, high = 0, len(nums)
            while low < high:
                middle = (low + high) // 2
                if nums[middle] < value:
                    low = middle + 1
                else:
                    high = middle
            return low

        first = lower_bound(target)
        if first == len(nums) or nums[first] != target:
            return [-1, -1]
        return [first, lower_bound(target + 1) - 1]
