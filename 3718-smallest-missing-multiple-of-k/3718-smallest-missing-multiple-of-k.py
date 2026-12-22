class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        s = set(nums)
        res = k
        while res in s:
            res+=k
        return res 
        