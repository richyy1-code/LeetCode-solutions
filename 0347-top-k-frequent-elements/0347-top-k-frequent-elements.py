class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        rev = {}
        for num, count in counts.items():
            if count not in rev:
                rev[count]=[]
            rev[count].append(num)
        res = []
        for count in sorted(rev,reverse=True):
            for num in rev[count]:
                res.append(num)
                k-=1
                if k==0:
                    return res

        

        