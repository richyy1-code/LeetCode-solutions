class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        my_dict = {}
        for i in range(len(numbers)):
            diff = target - numbers[i]
            if diff in my_dict:
                return [my_dict[diff]+1, i+1]
            my_dict[numbers[i]] = i
        