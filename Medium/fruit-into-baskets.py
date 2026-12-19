# Problem: Fruit Into Baskets
# Topics: Sliding Window
# Difficulty: Medium
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/fruit-into-baskets/

class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        counts = {}
        left = most = 0
        for right, fruit in enumerate(fruits):
            counts[fruit] = counts.get(fruit, 0) + 1
            while len(counts) > 2:
                counts[fruits[left]] -= 1
                if counts[fruits[left]] == 0:
                    del counts[fruits[left]]
                left += 1
            most = max(most, right - left + 1)
        return most
