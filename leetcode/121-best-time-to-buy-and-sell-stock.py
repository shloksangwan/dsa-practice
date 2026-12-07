"""
Problem: Best Time to Buy and Sell Stock
Link:    https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
Idea:    Scan once, tracking the lowest price so far; the best profit is the
         largest gap between today's price and that running minimum.
Time:    O(n)
Space:   O(1)
"""

from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest = float("inf")
        best = 0
        for price in prices:
            lowest = min(lowest, price)
            best = max(best, price - lowest)
        return best


def solve():
    s = Solution()
    assert s.maxProfit([7, 1, 5, 3, 6, 4]) == 5
    assert s.maxProfit([7, 6, 4, 3, 1]) == 0
    assert s.maxProfit([2, 4, 1]) == 2
    assert s.maxProfit([5]) == 0
    print("All test cases passed.")


if __name__ == "__main__":
    solve()
