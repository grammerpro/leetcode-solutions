# Problem: Find All Numbers Disappeared in an Array
# Topics: Arrays
# Difficulty: Easy
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/

class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        for value in nums:
            index = abs(value) - 1
            if nums[index] > 0:
                nums[index] = -nums[index]
        return [index + 1 for index, value in enumerate(nums) if value > 0]
