class Solution:
    def myAtoi(self, s: str) -> int:
        s = s.strip()
        if not s:
            return 0
        result = 0
        max_int = (2**31)-1
        min_int = -2**31
        sign = 1
        i = 0
        if s[0] == '-':
            i += 1
            sign = -1
        elif s[0]=='+':
            i += 1
        for j in range(i,len(s)):
            char = s[j]
            if "0"<=char<="9":
                char = int(char)
                result = result * 10 + char
            else:
                break
        result *= sign
        return max(min_int, min(max_int, result))


        