class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count = {}
        for a, b in zip(s, t):
            count[a] = count.get(a,0) + 1
            count[b] = count.get(b,0) - 1
        return all(x==0 for x in count.values())
        # for value in count.values():
        #     if value != 0:
        #         return False
        # return True
        
        

        # if len(s) != len(t):
        #     return False
        # return sorted(s) == sorted(t)

        # if len(s) != len(t):
        #     return False
        # count = [0] * 26
        # for a, b in zip(s, t):
        #     count[ord(a) - ord('a')] += 1
        #     count[ord(b) - ord('a')] -= 1
        # return all(c == 0 for c in count)
        
        