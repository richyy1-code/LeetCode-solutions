import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        buckets = [[] for _ in range(len(nums)+1)]
        for num, count in counts.items():
            buckets[count].append(num)
        res = []
        for i in range(len(buckets)-1, 0, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res
        return res
                



        # counts = {}
        # for num in nums:
        #     counts[num] = counts.get(num, 0) + 1
        # freq_list = []
        # for num, count in counts.items():
        #     freq_list.append((count*-1, num))
        # heapq.heapify(freq_list)
        # res = []
        # for _ in range(k):
        #     res.append(heapq.heappop(freq_list)[1])
        # return res
    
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

        

        