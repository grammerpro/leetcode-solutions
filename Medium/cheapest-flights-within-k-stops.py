# Problem: Cheapest Flights Within K Stops
# Topics: Graphs
# Difficulty: Medium
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/cheapest-flights-within-k-stops/

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        infinity = float("inf")
        prices = [infinity] * n
        prices[src] = 0
        # Each round allows one more flight; k stops means k + 1 flights.
        for _ in range(k + 1):
            updated = prices[:]
            for origin, destination, price in flights:
                if prices[origin] + price < updated[destination]:
                    updated[destination] = prices[origin] + price
            prices = updated
        return -1 if prices[dst] == infinity else prices[dst]
