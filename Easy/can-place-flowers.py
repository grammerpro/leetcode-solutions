# Problem: Can Place Flowers
# Topics: Greedy
# Difficulty: Easy
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/can-place-flowers/

class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        size = len(flowerbed)
        for index in range(size):
            if n <= 0:
                break
            if (flowerbed[index] == 0
                    and (index == 0 or flowerbed[index - 1] == 0)
                    and (index == size - 1 or flowerbed[index + 1] == 0)):
                flowerbed[index] = 1
                n -= 1
        return n <= 0
