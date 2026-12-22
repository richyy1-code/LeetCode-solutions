class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        result = k
        while True:
            if result not in nums:
                return result
            result+=k
        