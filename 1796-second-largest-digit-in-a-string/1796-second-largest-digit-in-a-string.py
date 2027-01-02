import heapq
class Solution:
    def secondHighest(self, s: str) -> int:
        digits = set()
        for c in s:
            if c.isdigit():
                digits.add(int(c))
        if len(digits) <= 1: return -1
        digits = list(digits)
        return sorted(digits)[-2]


