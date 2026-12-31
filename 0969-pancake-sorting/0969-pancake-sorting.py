class Solution:
    def pancakeSort(self, arr: list[int]) -> list[int]:
        if arr == sorted(arr):
            return []
        res = []
        value = len(arr)
        while value > 0:
            start = 0
            k = 0
            while arr[k] != value:
                k+=1
            res.append(k+1)
            while start < k:
                arr[k], arr[start] = arr[start], arr[k]
                start+=1
                k-=1
            left = 0
            right = value - 1
            while left < right:
                arr[left], arr[right] = arr[right], arr[left]
                left += 1
                right -= 1
            res.append(value)
            value -= 1
        return res
            
            


        