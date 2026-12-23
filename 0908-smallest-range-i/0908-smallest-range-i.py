class Solution:
    def smallestRangeI(self, nums: list[int], k: int) -> int:
        m = max(nums)
        s = min(nums)
        m+=(k*-1)
        s+=k
        res = m-s
        return 0 if res<0 else res        