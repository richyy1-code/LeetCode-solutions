class Solution:
    def myAtoi(self, s: str) -> int:
        s = s.strip()
        if not s:
            return 0
        result = 0
        negative = False
        if s[0] == '-':
            s=s[1:]
            negative = True
        elif s[0]=='+':
            s=s[1:]
        for char in s:
            if char.isdigit():
                char = int(char)
                result = result * 10 + char
            else:
                if negative:
                    result *= -1
                    return result if result>-2**31 else -2**31
                else:
                    return result if result<(2**31)-1 else (2**31)-1

        if negative:
            result *= -1
            return result if result>-2**31 else -2**31
        else:
            return result if result<(2**31)-1 else (2**31)-1


        