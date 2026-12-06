class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        # nums.sort()
        # for i in range(len(nums)):
        #     if nums[i] != i:
        #         return i
        # return len(nums)

        # copies = set(nums)
        # for num in range(len(nums)+1):
        #     if num not in copies:
        #         return num

        n = len(nums)
        return int((n*(n+1)/2)-sum(nums))



        