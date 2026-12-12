class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        total = 0
        for num in nums:
            total ^= num
        return total
        
        
        
        
        
        # seen = set()
        # for num in nums:
        #     if num in seen:
        #         seen.remove(num)
        #     else:
        #         seen.add(num)
        # return list(seen)[0]
        