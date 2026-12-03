"""
Problem: Valid Parentheses
Link:    https://leetcode.com/problems/valid-parentheses/
Idea:    Push every opening bracket onto a stack; each closing bracket must match
         the top of the stack. The string is valid if the stack is empty at the end.
Time:    O(n)
Space:   O(n)
"""


class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []
        for ch in s:
            if ch in pairs:
                if not stack or stack.pop() != pairs[ch]:
                    return False
            else:
                stack.append(ch)
        return not stack


def solve():
    s = Solution()
    assert s.isValid("()") is True
    assert s.isValid("()[]{}") is True
    assert s.isValid("(]") is False
    assert s.isValid("([])") is True
    assert s.isValid("([)]") is False
    assert s.isValid("(") is False
    assert s.isValid("]") is False
    print("All test cases passed.")


if __name__ == "__main__":
    solve()
