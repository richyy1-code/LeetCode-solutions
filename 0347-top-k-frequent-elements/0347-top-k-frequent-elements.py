import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        min_k = []
        for num, count in counts.items():
            heapq.heappush(min_k, (count, num))
            k-=1
            if k==0:
                break
        for pair in min_k:
            del counts[pair[1]]
        for num, count in counts.items():
            heapq.heappush(min_k, (count, num))
            heapq.heappop(min_k)
        res = []
        for each in min_k:
            res.append(each[1])
        return res
        


        


        # counts = {}
        # for num in nums:
        #     counts[num] = counts.get(num, 0) + 1
        # rev = {}
        # for num, count in counts.items():
        #     if count not in rev:
        #         rev[count]=[]
        #     rev[count].append(num)
        # res = []
        # for count in sorted(rev,reverse=True):
        #     for num in rev[count]:
        #         res.append(num)
        #         k-=1
        #         if k==0:
        #             return res

        

        