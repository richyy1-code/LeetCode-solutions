class Solution:
    def longestPalindrome(self, s: str) -> str:
        def expand(l, r):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return l + 1, r - 1

        start, length = 0, 0
        for i in range(len(s)):
            for l, r in (expand(i, i), expand(i, i + 1)):  
                if r - l + 1 > length:
                    start, length = l, r - l + 1

        return s[start:start + length]
       
        # res = ""
        # resLen = 0

        # for i in range(len(s)):
        #     l,r = i,i
        #     while l>=0 and r<len(s) and s[l]==s[r]:
        #         if r-l+1>resLen:
        #             res = s[l:r+1]
        #             resLen = r-l+1
        #         l-=1
        #         r+=1

        #     l,r = i,i+1
        #     while l>=0 and r<len(s) and s[l]==s[r]:
        #         if r-l+1>resLen:
        #             res = s[l:r+1]
        #             resLen = r-l+1
        #         l-=1
        #         r+=1
        # return res


























        # res = ""
        # resLen = 0

        # for i in range(len(s)):
        #     l, r = i, i
        #     while l >= 0 and r < len(s) and s[l] == s[r]:
        #         if (r-l+1) > resLen:
        #             res = s[l:r+1]
        #             resLen = r-l+1
        #         l -= 1
        #         r += 1
    
        #     l, r = i, i+1
        #     while l >= 0 and r < len(s) and s[l] == s[r]:
        #         if (r-l+1) > resLen:
        #             res = s[l:r+1]
        #             resLen = r-l+1
        #         l -= 1
        #         r += 1

        # return res










        # if len(s) == 1:
        #     return s
        # res = ""
        # for i in range(len(s)):
        #     string = ""
        #     for j in range(i, len(s)):
        #         string += s[j]
        #         if string == string[::-1]:
        #             if len(string) > len(res):
        #                 res = string
        # return res

        


        
                    




