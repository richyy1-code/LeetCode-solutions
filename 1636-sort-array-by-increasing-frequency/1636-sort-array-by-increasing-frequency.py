class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        count = {}
        for num in nums:
            count[num]=count.get(num,0)+1
        rev = {}
        for n,c in count.items():
            if c not in rev:
                rev[c]=[]
            rev[c].append(n)
        for value in rev.values():
            value.sort(reverse=True)
        result = []
        for each in sorted(rev):
            for n in rev[each]:
                for i in range(each):
                    result.append(n)
        return result
        

            

         