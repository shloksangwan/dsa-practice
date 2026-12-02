"""
Problem: Two Sum
Link:    https://leetcode.com/problems/two-sum/
Idea:    Walk the array once, remembering each value's index in a hash map;
         for each number, check whether its complement (target - num) was already seen.
Time:    O(n)
Space:   O(n)
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}  # value -> index
        for i, num in enumerate(nums):
            need = target - num
            if need in seen:
                return [seen[need], i]
            seen[num] = i
        return []


def solve():
    s = Solution()
    assert s.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert s.twoSum([3, 2, 4], 6) == [1, 2]
    assert s.twoSum([3, 3], 6) == [0, 1]
    print("All test cases passed.")


if __name__ == "__main__":
    solve()
