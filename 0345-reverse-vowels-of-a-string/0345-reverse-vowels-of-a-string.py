class Solution:
    def reverseVowels(self, s: str) -> str:
        l, r = 0, len(s)-1
        vowels = {'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'}
        chars = list(s)
        while l<r:
            if chars[l] not in vowels:
                l+=1
            elif chars[r] not in vowels:
                r-=1
            else:
                chars[l], chars[r] = chars[r], chars[l]
                l+=1
                r-=1
        return ''.join(chars)


            
        