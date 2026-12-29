# Problem: Candy
# Topics: Greedy
# Difficulty: Hard
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/candy/

class Solution:
    def candy(self, ratings: List[int]) -> int:
        size = len(ratings)
        candies = [1] * size
        for index in range(1, size):
            if ratings[index] > ratings[index - 1]:
                candies[index] = candies[index - 1] + 1
        for index in range(size - 2, -1, -1):
            if ratings[index] > ratings[index + 1]:
                candies[index] = max(candies[index], candies[index + 1] + 1)
        return sum(candies)
